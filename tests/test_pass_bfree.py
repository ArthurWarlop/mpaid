"""The B-Free pass: the five crops, the checkpoint, the model, the pass contract."""

from __future__ import annotations

import io
import math
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import bfree, registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")

P, G, C = bfree.PATCH, bfree.GRID, bfree.CROP


def _rgb(width: int, height: int, seed: int = 0) -> np.ndarray[Any, np.dtype[np.uint8]]:
    return np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    buffer = io.BytesIO()
    Image.fromarray(_rgb(width, height, seed)).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def _normalized(rgb: np.ndarray[Any, np.dtype[np.uint8]]) -> np.ndarray[Any, Any]:
    return ((rgb.astype(np.float32) / 255.0 - bfree.MEAN) / bfree.STD).transpose(2, 0, 1)


def _token_crops(embeddings: Any) -> Any:
    """Upstream's cropping, on the token grid of the whole image (B-Free ``Wrapper5crops``)."""
    rows, cols = embeddings.shape[-2:]
    if rows < G or cols < G:
        reps = (max(math.ceil(G / rows), 1), max(math.ceil(G / cols), 1))
        embeddings = embeddings.repeat(1, 1, *reps)[..., :G, :G]
        rows, cols = G, G
    hs, ws = max((rows - G) // 2, 0), max((cols - G) // 2, 0)
    e = embeddings
    return torch.cat(
        (
            e[:, :, hs : G + hs, ws : G + ws],
            e[:, :, :G, :G],
            e[:, :, -G:, :G],
            e[:, :, -G:, -G:],
            e[:, :, :G, -G:],
        ),
        0,
    )


def test_a_large_image_gives_the_centre_and_four_corner_crops() -> None:
    rgb = _rgb(C + 3 * P + 5, C + 2 * P + 9)  # 39 x 38 whole patches plus remainders
    batch, tiled = bfree.crops(rgb)
    assert not tiled
    assert batch.shape == (5, 3, C, C)
    whole = rgb[: 38 * P, : 39 * P]
    expected = [
        whole[P : P + C, P : P + C],  # centre: (38 - 36) // 2 and (39 - 36) // 2 patches
        whole[:C, :C],
        whole[-C:, :C],
        whole[-C:, -C:],
        whole[:C, -C:],
    ]
    for got, want in zip(batch, expected, strict=True):
        np.testing.assert_allclose(got, _normalized(want), atol=1e-6)


@pytest.mark.parametrize(("width", "height"), [(256, 256), (300, 700), (700, 300), (40, 33)])
def test_a_small_image_is_tiled_into_one_crop(width: int, height: int) -> None:
    rgb = _rgb(width, height)
    batch, tiled = bfree.crops(rgb)
    assert tiled
    assert batch.shape == (1, 3, C, C)
    whole = rgb[: height // P * P, : width // P * P]
    reps = (math.ceil(C / whole.shape[0]), math.ceil(C / whole.shape[1]), 1)
    np.testing.assert_allclose(batch[0], _normalized(np.tile(whole, reps)[:C, :C]), atol=1e-6)


@pytest.mark.parametrize(
    ("width", "height"), [(C + 3 * P + 5, C + 2 * P + 9), (300, 700), (256, 256)]
)
def test_pixel_crops_give_the_tokens_upstream_crops_from_the_whole_image(
    width: int, height: int
) -> None:
    torch.manual_seed(0)
    embed = torch.nn.Conv2d(3, 4, kernel_size=P, stride=P)
    image = torch.from_numpy(_normalized(_rgb(width, height)).copy())[None]
    batch, tiled = bfree.crops(_rgb(width, height))
    with torch.inference_mode():
        upstream = _token_crops(embed(image))
        ours = embed(torch.from_numpy(batch))
    if tiled:  # upstream's five crops are then the same
        assert all(torch.equal(upstream[0], upstream[i]) for i in range(1, 5))
        upstream = upstream[:1]
    torch.testing.assert_close(ours, upstream, atol=1e-5, rtol=1e-5)


def test_the_checkpoint_must_hold_a_state_dict_of_tensors() -> None:
    with pytest.raises(ValueError, match="no 'model'"):
        bfree.state_dict({"epoch": 3})
    with pytest.raises(ValueError, match="not a tensor"):
        bfree.state_dict({"model": {"w": 1.0}})
    state = bfree.state_dict({"model": {"w": torch.ones(2)}})
    assert list(state) == ["w"]


def test_the_model_takes_the_upstream_state_dict_strictly() -> None:
    timm = pytest.importorskip("timm")
    source = timm.create_model(bfree.ARCHITECTURE, pretrained=False, img_size=C, num_classes=1)
    state = {k: v.clone() for k, v in source.state_dict().items()}
    assert tuple(state["pos_embed"].shape) == (1, G * G, 768)
    assert tuple(state["reg_token"].shape) == (1, 4, 768)
    model = bfree.build_model(state)
    assert not model.training
    with pytest.raises(RuntimeError, match="Unexpected key"):
        bfree.build_model({**state, "extra": torch.zeros(1)})


class _Fixed(torch.nn.Module):
    def __init__(self, logits: list[float]) -> None:
        super().__init__()
        self.anchor = torch.nn.Parameter(torch.zeros(1))
        self.logits = logits
        self.seen: list[Any] = []

    def forward(self, images: Any) -> Any:
        self.seen.append(images)
        return torch.tensor(self.logits[: images.shape[0]])[:, None]


def test_the_pass_scores_the_sigmoid_of_the_mean_logit() -> None:
    p = bfree.BFree(device="cpu")
    assert isinstance(p, Pass)
    model = _Fixed([1.0, 2.0, 3.0, -1.0, 0.0])
    p._model = model
    result = p.run(_image(C + 20, C + 40))
    assert result.score == pytest.approx(1.0 / (1.0 + math.exp(-1.0)))
    assert result.evidence == {"logit": 1.0, "crops": 5, "tiled": False}
    assert tuple(model.seen[0].shape) == (5, 3, C, C)
    small = p.run(_image(256, 256))
    assert small.evidence == {"logit": 1.0, "crops": 1, "tiled": True}


def test_a_tiny_image_abstains() -> None:
    result = bfree.BFree(device="cpu").run(_image(31, 200))
    assert result.score is None
    assert result.abstain_reason == "short side below 32 px"


def test_the_pass_is_registered_with_its_pinned_archive() -> None:
    assert registry.weights_of("bfree") == bfree.WEIGHTS
    assert "bfree" in registry.DEFAULT
    assert [w.filename for w in bfree.WEIGHTS] == ["BFREE_dino2reg4.zip"]
    assert bfree.CHECKPOINT.startswith("BFREE_dino2reg4/")
