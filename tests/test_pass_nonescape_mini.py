"""The nonescape mini pass: upstream preprocessing, model loading and the pass contract."""

from __future__ import annotations

import hashlib
import io
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import nonescape_mini as nm
from mpaid.passes import registry
from mpaid.passes.base import Pass
from mpaid.weights import WeightFile

torch = pytest.importorskip("torch")
pytest.importorskip("torchvision")


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


@pytest.mark.filterwarnings("ignore:The image decoding and encoding:DeprecationWarning")
@pytest.mark.parametrize(("width", "height"), [(512, 700), (900, 450), (256, 256), (33, 97)])
def test_preprocessing_matches_the_upstream_transform(width: int, height: int) -> None:
    v2 = pytest.importorskip("torchvision.transforms.v2")
    upstream = v2.Compose(
        [
            v2.ToImage(),
            v2.Resize(256),
            v2.CenterCrop(224),
            v2.JPEG(quality=100),
            v2.ToDtype(torch.float32, scale=True),
            v2.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ]
    )
    image = _image(width, height)
    got = nm.preprocess(image.rgb)
    assert got.shape == (3, 224, 224)
    assert got.dtype == torch.float32
    np.testing.assert_allclose(got.numpy(), np.asarray(upstream(image.pil())), atol=1e-6)


@pytest.fixture
def random_weights(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> WeightFile:
    """Randomly initialized weights in the upstream layout, as a verified weight file."""
    from safetensors.torch import save
    from torchvision.models import efficientnet_v2_s

    monkeypatch.setenv("MPAID_DATA_ROOT", str(tmp_path / "data"))
    torch.manual_seed(0)
    state = {
        f"backbone.{k}": v.contiguous()
        for k, v in efficientnet_v2_s(weights=None, num_classes=1024).state_dict().items()
    }
    state["head.weight"] = torch.randn(2, 1024)
    state["head.bias"] = torch.zeros(2)
    data = save(state)
    weights = WeightFile("toy-nonescape", "https://example.org", "mini.safetensors",
                         hashlib.sha256(data).hexdigest(), len(data))  # fmt: skip
    weights.path.parent.mkdir(parents=True)
    weights.path.write_bytes(data)
    return weights


def test_the_score_is_the_second_softmax_class(random_weights: WeightFile) -> None:
    detector = nm.NonescapeMini(device="cpu", weights=random_weights)
    image = _image(300, 260)
    result = detector.run(image)
    with torch.inference_mode():
        logits = detector._loaded()(nm.preprocess(image.rgb)[None])
    assert result.score == pytest.approx(float(logits.softmax(-1)[0, 1]), abs=1e-6)
    assert isinstance(result.evidence["logit"], float)


def test_tiny_images_abstain_without_loading_weights() -> None:
    result = nm.NonescapeMini(device="cpu").run(_image(nm.MIN_SIDE - 1, 400))
    assert result.score is None
    assert result.abstained


def test_it_is_registered() -> None:
    assert isinstance(nm.NonescapeMini(), Pass)
    assert registry.weights_of("nonescape_mini") == nm.WEIGHTS
