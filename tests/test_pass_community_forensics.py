"""The Community Forensics pass: upstream preprocessing, model loading and the pass contract."""

from __future__ import annotations

import hashlib
import io
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import community_forensics as cf
from mpaid.passes import registry
from mpaid.passes.base import Pass
from mpaid.weights import WeightFile

torch = pytest.importorskip("torch")
pytest.importorskip("timm")


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


@pytest.mark.parametrize(("width", "height"), [(512, 700), (900, 450), (256, 256), (391, 397)])
def test_preprocessing_matches_the_upstream_torchvision_transform(width: int, height: int) -> None:
    transforms = pytest.importorskip("torchvision.transforms")
    upstream = transforms.Compose(
        [
            transforms.Resize(cf.RESIZE),
            transforms.CenterCrop(cf.CROP),
            transforms.ToTensor(),
            transforms.Normalize(mean=cf.MEAN.tolist(), std=cf.STD.tolist()),
        ]
    )
    image = _image(width, height)
    expected = upstream(image.pil()).numpy()
    got = cf.preprocess(image.rgb)
    assert got.shape == (3, cf.CROP, cf.CROP)
    assert got.dtype == np.float32
    np.testing.assert_allclose(got, expected, atol=1e-5)


@pytest.fixture
def random_weights(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> WeightFile:
    """Randomly initialized weights in the upstream layout, as a verified weight file."""
    import timm
    from safetensors.torch import save_file

    monkeypatch.setenv("MPAID_DATA_ROOT", str(tmp_path / "data"))
    torch.manual_seed(0)
    model = timm.create_model(cf.ARCHITECTURE, pretrained=False, num_classes=1)
    source = tmp_path / "model.safetensors"
    save_file({f"vit.{k}": v.contiguous() for k, v in model.state_dict().items()}, str(source))
    data = source.read_bytes()
    weights = WeightFile("toy-commfor", "https://example.org", "model.safetensors",
                         hashlib.sha256(data).hexdigest(), len(data))  # fmt: skip
    weights.path.parent.mkdir(parents=True)
    weights.path.write_bytes(data)
    return weights


def test_the_pass_scores_and_explains(random_weights: WeightFile) -> None:
    detector = cf.CommunityForensics(device="cpu", weights=random_weights)
    result = detector.run(_image(300, 200))
    assert result.score is not None
    assert 0.0 <= result.score <= 1.0
    logit = result.evidence["logit"]
    assert isinstance(logit, float)
    assert result.score == pytest.approx(1 / (1 + np.exp(-logit)), abs=1e-4)


def test_tiny_images_abstain_without_loading_weights() -> None:
    detector = cf.CommunityForensics(device="cpu")
    result = detector.run(_image(cf.MIN_SIDE - 1, 400))
    assert result.abstained
    assert result.abstain_reason is not None
    assert "short side" in result.abstain_reason


def test_a_state_dict_in_another_layout_is_refused() -> None:
    with pytest.raises(ValueError, match=r"'vit\.'"):
        cf.build_model({"blocks.0.attn.qkv.weight": torch.zeros(1)})


def test_it_is_registered_by_default() -> None:
    detector = registry.load_pass("community_forensics")
    assert isinstance(detector, Pass)
    assert "community_forensics" in registry.DEFAULT
    assert registry.weights_of("community_forensics") == cf.WEIGHTS
