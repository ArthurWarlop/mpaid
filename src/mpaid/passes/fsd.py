"""Forensic Self-Descriptions (Nguyen, Azizpour and Stamm, CVPR 2025), run as published.

A zero-shot detector that never saw a generated image. Eight 15 x 15 prediction-error filters,
learned on real photos, leave the part of an image they cannot predict (its residual). The image
is then described by how each residual pixel follows from its neighbours: the solution of one
least-squares problem per image, 960 numbers. A Gaussian mixture fitted on real photos says how
usual that description is, and an unusual one is called AI.

Upstream: <https://github.com/ductai199x/Forensic-Self-Descriptions-CVPR25> at ``50f2eae``
(CC BY-NC-SA 4.0: non-commercial, share-alike). Nothing of it is copied: the code below is my own
reimplementation of ``FSDDetector.score``, and the three weight files (pickles, 57 MB, release
v1.2.0) are fetched at install time, pinned by SHA-256 and read with ``weights_only=True``.
Checklist rank 1, issue #7.

Inference, in float64 on the CPU (MPS has no float64):

- the grey image (PIL's ``L``, 0 to 255) minus its prediction by each filter, with the 7 px
  border cut off;
- the residuals are resized so that the short side is 1,024 px (small images are enlarged) and
  cropped to the central 1,024 x 1,024 px;
- at three scales (1, 1/2, 1/4), every 11 x 11 window of the eight residuals gives one equation:
  the sum of the eight centre values from the 8 x 120 other ones. The ridge solution whose
  weights sum to one per residual is the description;
- twenty residual MLPs transform it, and the mixture's log-likelihood is standardized into
  upstream's z-score, where lower means more likely AI and -2 is upstream's threshold.

Upstream builds the least-squares matrix from every window, about 4.5 s per image on my Mac.
:func:`gram` computes the same sums from their shift structure instead, several times faster.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Final, cast

import numpy as np
from numpy.typing import NDArray

from mpaid.image import LoadedImage
from mpaid.passes.base import Family, PassMeta, PassResult
from mpaid.weights import WeightFile, load_pickle

if TYPE_CHECKING:
    import torch

MODEL_ID: Final = "fsd-v1.2.0"
_RELEASE: Final = (
    "https://github.com/ductai199x/Forensic-Self-Descriptions-CVPR25/releases/download/v1.2.0/"
)
WEIGHTS: Final = (
    WeightFile(
        MODEL_ID,
        _RELEASE + "fre.pt",
        "fre.pt",
        sha256="d95b9c50837dbf7b660bbefa20cdaa5db5e59601a9d6544573c10e78e04906bb",
        size=9_861,
    ),
    WeightFile(
        MODEL_ID,
        _RELEASE + "fsd_transforms.pt",
        "fsd_transforms.pt",
        sha256="1e87d792b413101e58d9de71551182a1fab8b879ca6f6ba9780b6adcb9a5a699",
        size=42_177_409,
    ),
    WeightFile(
        MODEL_ID,
        _RELEASE + "gmm.pt",
        "gmm.pt",
        sha256="0f9fa030a3d5816266d0329fd0fb614b65e322d4bda6d083613c713bfe9bc829",
        size=14_786_229,
    ),
)
FILTERS: Final = 8
FILTER_SIZE: Final = 15
WINDOW: Final = 11
SCALES: Final = 3
SIDE: Final = 1024
RIDGE: Final = 1e-5
BAND: Final = 4
"""Image rows per block of the Gram sums: speed only, any value gives the same sums."""
STRIP: Final = 64
"""Image rows filtered at once: memory and speed only, any value gives the same residuals.

PyTorch's float64 convolution holds a copy of the whole filter window for every pixel: 1.8 kB per
pixel, or 77 GB for a 43-megapixel image filtered in one go.
"""
TRAIN_MEAN: Final = -42.25325127289017
TRAIN_STD: Final = 706.0556010649537
"""Mean and standard deviation of upstream's log-likelihood on its real images (config.json)."""
THRESHOLD: Final = -2.0
"""Upstream's default z-score threshold: an image below it is called AI."""
MIN_SIDE: Final = 32


def gram(x: torch.Tensor, window: int = WINDOW) -> torch.Tensor:
    """The sum over every ``window x window`` window of ``x`` of the window's outer product.

    ``x`` is ``(k, h, w)``; with ``v`` a window flattened in ``(channel, row, column)`` order, the
    result is the ``(k * window^2, k * window^2)`` matrix of the sums of ``v v^T``.

    Entry ``(a, i; b, j)`` sums ``x_a(p + i) x_b(p + j)`` over the windows' corners ``p``. Moving
    both offsets by one pixel keeps every term but those on two edges, so only the entries with a
    zero offset in each direction are summed over the whole image; the others follow from them
    by adding one edge and removing the other.
    """
    import torch

    k, h, w = x.shape
    rows, cols = h - window + 1, w - window + 1
    m = window * k
    # u[q, p] holds the k values at row q of the columns p to p + window - 1, as (column, k).
    u = x.permute(1, 2, 0).unfold(1, window, 1).permute(0, 1, 3, 2).reshape(h, cols, m)
    first, last = u[:, 0], u[:, -1]
    # Products with the first column (k values) of one side, for every lag between the two rows,
    # summed a few rows at a time so that the operands stay in the processor's cache.
    left = torch.zeros(window, k, m, dtype=x.dtype)
    right = torch.zeros(window, m, k, dtype=x.dtype)
    for start in range(0, rows, BAND):
        stop = min(start + BAND, rows)
        a = u[start:stop].reshape(-1, m)
        for d in range(window):
            b = u[start + d : stop + d].reshape(-1, m)
            left[d].addmm_(a[:, :k].T, b)
            right[d].addmm_(a.T, b[:, :k])
    out = torch.empty(window, window, m, m, dtype=x.dtype)
    for d in range(window):  # the lag between the two rows
        s = torch.empty(window, k, window, k, dtype=x.dtype)
        s[0] = left[d].reshape(k, window, k)
        s[:, :, 0] = right[d].reshape(window, k, k)
        gone = (first[:rows].T @ first[d : d + rows]).reshape(window, k, window, k)
        new = (last[:rows].T @ last[d : d + rows]).reshape(window, k, window, k)
        for i in range(1, window):
            s[i, :, 1:] = s[i - 1, :, :-1] - gone[i - 1, :, :-1] + new[i, :, 1:]
        lagged = s.reshape(m, m)
        out[0, d] = lagged
        for i in range(1, window - d):
            top, bottom = i - 1, i + rows - 1
            lagged = lagged - u[top].T @ u[top + d] + u[bottom].T @ u[bottom + d]
            out[i, i + d] = lagged
    for i in range(window):
        for j in range(i):
            out[i, j] = out[j, i].T
    # (row i, row j, (col, k), (col, k)) -> ((k, row, col), (k, row, col))
    full = out.reshape(window, window, window, k, window, k).permute(3, 0, 2, 5, 1, 4)
    return full.reshape(k * window**2, k * window**2)


def prediction_filters(state: Mapping[str, object]) -> torch.Tensor:
    """The eight filters that predict a pixel from its neighbours: centre 0, the rest sums to 1."""
    import torch

    w = state.get("w")
    if not isinstance(w, torch.Tensor) or tuple(w.shape) != (FILTERS, 1, FILTER_SIZE, FILTER_SIZE):
        raise ValueError(f"{MODEL_ID}: fre.pt does not hold {FILTERS} filters")
    flat = w.double().reshape(FILTERS, -1)
    centre = flat.shape[1] // 2
    flat = flat - flat.mean(1, keepdim=True) + 1 / (flat.shape[1] - 1)
    flat[:, centre] = 0.0
    flat = flat / flat.sum(1, keepdim=True)
    return flat.reshape(FILTERS, 1, FILTER_SIZE, FILTER_SIZE)


def residuals(grey: NDArray[np.uint8], filters: torch.Tensor) -> torch.Tensor:
    """The filters' residuals, resized and cropped to ``(8, 1024, 1024)``."""
    import torch
    from torch.nn import functional as f

    x = torch.from_numpy(np.array(grey)).double()[None, None]  # pyright: ignore[reportUnknownMemberType]
    border = FILTER_SIZE // 2
    height, width = grey.shape[0] - 2 * border, grey.shape[1] - 2 * border
    r = torch.empty(FILTERS, height, width, dtype=torch.float64)
    for start in range(0, height, STRIP):
        stop = min(start + STRIP, height)
        strip = x[:, :, start : stop + 2 * border]
        r[:, start:stop] = (strip[:, :, border:-border, border:-border] - f.conv2d(strip, filters))[
            0
        ]
    scale = SIDE / min(height, width)
    size = (round(height * scale), round(width * scale))
    top, left = (size[0] - SIDE) // 2, (size[1] - SIDE) // 2
    out = torch.empty(FILTERS, SIDE, SIDE, dtype=torch.float64)
    for k in range(FILTERS):  # one at a time: a long, thin image is resized to a very large one
        resized = f.interpolate(r[k : k + 1, None], size=size, mode="bilinear", align_corners=False)
        out[k] = resized[0, 0, top : top + SIDE, left : left + SIDE]
    return out


def describe(r: torch.Tensor) -> torch.Tensor:
    """The 960 least-squares weights that describe the residuals ``r``."""
    import torch
    from torch.nn import functional as f

    n = FILTERS * WINDOW**2
    total = torch.zeros(n, n, dtype=torch.float64)
    half = WINDOW // 2
    for level in range(SCALES):
        x = f.interpolate(r[None], scale_factor=1 / 2**level, mode="bilinear", align_corners=False)
        total += gram(f.pad(x, (half, half, half, half), mode="reflect")[0])
    centres = torch.arange(n) % WINDOW**2 == WINDOW**2 // 2
    neighbours = ~centres
    free = int(neighbours.sum().item())
    lhs = torch.zeros(free + FILTERS, free + FILTERS, dtype=torch.float64)
    lhs[:free, :free] = total[neighbours][:, neighbours]
    lhs.diagonal()[:free] += RIDGE
    for k in range(FILTERS):  # the weights of each residual sum to one
        block = slice(k * (WINDOW**2 - 1), (k + 1) * (WINDOW**2 - 1))
        lhs[free + k, block] = 1.0
        lhs[block, free + k] = 1.0
    rhs = torch.ones(free + FILTERS, dtype=torch.float64)
    rhs[:free] = total[neighbours][:, centres].sum(1)
    solve = cast("Callable[[torch.Tensor, torch.Tensor], torch.Tensor]", torch.linalg.solve)  # pyright: ignore[reportUnknownMemberType]
    return solve(lhs, rhs)[:free]


def _tensor(data: Mapping[str, object], key: str, shape: tuple[int, ...]) -> torch.Tensor:
    import torch

    value = data.get(key)
    if not isinstance(value, torch.Tensor) or tuple(value.shape) != shape:
        raise ValueError(f"{MODEL_ID}: {key!r} is not a tensor of shape {shape}")
    return value.double()


@dataclass(frozen=True, slots=True)
class Model:
    """FSD's filters, transforms and mixture of real images."""

    filters: torch.Tensor
    transforms: list[dict[str, torch.Tensor]]
    precision: torch.Tensor
    """Cholesky factor of the mixture's shared precision matrix."""
    centres: torch.Tensor
    log_weights: torch.Tensor

    @classmethod
    def build(
        cls,
        filters: Mapping[str, object],
        transforms: Mapping[str, object],
        mixture: Mapping[str, object],
    ) -> Model:
        dim = FILTERS * (WINDOW**2 - 1)
        config, states = transforms.get("config"), transforms.get("transforms")
        if not isinstance(config, Mapping) or not isinstance(states, list) or not states:
            raise ValueError(f"{MODEL_ID}: fsd_transforms.pt has no transforms")
        hidden = config.get("hidden")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
        if not isinstance(hidden, int) or config.get("dim") != dim:  # pyright: ignore[reportUnknownMemberType]
            raise ValueError(f"{MODEL_ID}: unexpected transform configuration")
        shapes = {
            "net.0.weight": (hidden, dim),
            "net.0.bias": (hidden,),
            "net.2.weight": (hidden, hidden),
            "net.2.bias": (hidden,),
            "net.4.weight": (dim, hidden),
            "net.4.bias": (dim,),
        }
        layers: list[dict[str, torch.Tensor]] = []
        for state in states:  # pyright: ignore[reportUnknownVariableType]
            if not isinstance(state, Mapping) or set(state) != set(shapes):  # pyright: ignore[reportUnknownArgumentType]
                raise ValueError(f"{MODEL_ID}: unexpected transform layers")
            layers.append({key: _tensor(state, key, shape) for key, shape in shapes.items()})  # pyright: ignore[reportUnknownArgumentType]
        if mixture.get("covariance_type") != "tied":
            raise ValueError(f"{MODEL_ID}: the mixture's covariance is not shared")
        n = mixture.get("n_components")
        if not isinstance(n, int):
            raise ValueError(f"{MODEL_ID}: gmm.pt has no component count")
        precision = _tensor(mixture, "precisions_cholesky_", (dim, dim))
        return cls(
            filters=prediction_filters(filters),
            transforms=layers,
            precision=precision,
            centres=_tensor(mixture, "means_", (n, dim)) @ precision,
            log_weights=_tensor(mixture, "weights_", (n,)).log(),
        )

    def z_score(self, description: torch.Tensor) -> float:
        """Upstream's standardized log-likelihood of a description: lower is more likely AI."""
        import torch
        from torch.nn import functional as f

        x = description
        for t in self.transforms:
            y = f.gelu(f.linear(x, t["net.0.weight"], t["net.0.bias"]))
            y = f.gelu(f.linear(y, t["net.2.weight"], t["net.2.bias"]))
            x = x + f.linear(y, t["net.4.weight"], t["net.4.bias"])
        distance = ((x @ self.precision - self.centres) ** 2).sum(1)
        constant = float(self.precision.diagonal().log().sum().item())
        constant -= 0.5 * x.shape[0] * math.log(2 * math.pi)
        likelihood = torch.logsumexp(constant - 0.5 * distance + self.log_weights, dim=0)
        return (float(likelihood.item()) - TRAIN_MEAN) / TRAIN_STD


def probability(z: float) -> float:
    """A P(AI) that ranks like ``-z`` and is 0.5 at upstream's threshold.

    It is not calibrated. z-scores spread over orders of magnitude, so a plain sigmoid would
    round many of them to 1 and lose their order; the logit is the distance to the threshold on
    a logarithmic scale.
    """
    distance = THRESHOLD - z
    logit = math.copysign(math.log1p(abs(distance)), distance)
    return 1.0 / (1.0 + math.exp(-logit))


class FSD:
    """P(AI) from Forensic Self-Descriptions (how unusual an image's residuals are)."""

    meta: Final = PassMeta(
        id="fsd",
        version="1",
        family=Family.ZERO_SHOT,
        license="CC BY-NC-SA 4.0",
        min_memory_gb=8.0,
    )

    def __init__(self, *, weights: tuple[WeightFile, WeightFile, WeightFile] = WEIGHTS) -> None:
        self._weights = weights
        self._model: Model | None = None

    def _loaded(self) -> Model:
        if self._model is None:
            filters, transforms, mixture = (load_pickle(w) for w in self._weights)
            self._model = Model.build(filters, transforms, mixture)
        return self._model

    def z_score(self, image: LoadedImage) -> float:
        import torch
        from PIL import Image

        model = self._loaded()
        grey = np.asarray(Image.fromarray(image.rgb).convert("L"))
        with torch.inference_mode():
            return model.z_score(describe(residuals(grey, model.filters)))

    def run(self, image: LoadedImage) -> PassResult:
        if min(image.width, image.height) < MIN_SIDE:
            return self.meta.abstain(f"short side below {MIN_SIDE} px")
        z = self.z_score(image)
        if not math.isfinite(z):
            return self.meta.abstain("the description has no finite likelihood")
        return self.meta.result(probability(z), evidence={"z_score": round(z, 4)})
