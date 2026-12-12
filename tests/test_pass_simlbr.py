"""The SimLBR pass: upstream preprocessing, the backbone's conversion, the head, the contract."""

from __future__ import annotations

import io
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import registry, simlbr
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")
timm = pytest.importorskip("timm")

SMALL: str = "vit_small_patch16_dinov3"
"""A small DINOv3 ViT with the same layout as ViT-L/16, so tests stay fast."""


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


@pytest.mark.parametrize(("width", "height"), [(512, 700), (901, 450), (256, 256), (100, 40)])
def test_preprocessing_matches_the_upstream_torchvision_transform(width: int, height: int) -> None:
    v2 = pytest.importorskip("torchvision.transforms.v2")
    upstream = v2.Compose(
        [
            v2.ToImage(),
            v2.Resize((simlbr.SIZE, simlbr.SIZE), antialias=True),
            v2.ToDtype(torch.float32, scale=True),
            v2.Normalize(mean=simlbr.MEAN.tolist(), std=simlbr.STD.tolist()),
        ]
    )
    image = _image(width, height)
    got = simlbr.preprocess(image.rgb)
    assert got.shape == (3, simlbr.SIZE, simlbr.SIZE)
    # Pillow and torchvision may round a resized pixel differently, by one level of 255.
    levels = np.abs(got - upstream(image.pil()).numpy()) * simlbr.STD[:, None, None] * 255
    assert levels.max() < 1.01


def _as_hugging_face(state: dict[str, Any]) -> dict[str, Any]:
    """A timm DINOv3 state dict under the names of Meta's Hugging Face release."""
    embeddings = {v: k for k, v in simlbr._EMBEDDINGS.items()}
    layer = {v: k for k, v in simlbr._LAYER.items()}
    out: dict[str, Any] = {"embeddings.mask_token": torch.zeros(1, 1, 384)}
    for key, value in state.items():
        if key in embeddings:
            out[embeddings[key]] = value
            continue
        _, index, name = key.split(".", 2)
        if name == "attn.qkv.weight":
            for part, weight in zip("qkv", value.chunk(3), strict=True):
                out[f"layer.{index}.attention.{part}_proj.weight"] = weight
            for part in "qv":
                out[f"layer.{index}.attention.{part}_proj.bias"] = torch.zeros(384)
            continue
        known = next(k for k in layer if name == k or name.startswith(k + "."))
        out[f"layer.{index}.{layer[known]}{name[len(known) :]}"] = value
    return out


def test_the_backbone_is_converted_to_timm(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(simlbr, "ARCHITECTURE", SMALL)
    torch.manual_seed(0)
    source = timm.create_model(SMALL, pretrained=False, img_size=simlbr.SIZE, num_classes=0).eval()
    release = _as_hugging_face(source.state_dict())
    model = simlbr.build_backbone(simlbr.convert_backbone(release))
    images = torch.randn(1, 3, simlbr.SIZE, simlbr.SIZE)
    with torch.inference_mode():
        torch.testing.assert_close(model(images), source.forward_features(images)[:, 0])


def test_an_unexpected_backbone_is_refused() -> None:
    with pytest.raises(ValueError, match="unexpected key"):
        simlbr.convert_backbone({"pooler.weight": torch.zeros(1)})
    with pytest.raises(ValueError, match="unexpected key"):
        simlbr.convert_backbone({"layer.0.mlp.gate_proj.weight": torch.zeros(1)})
    with pytest.raises(ValueError, match="is not zero"):
        simlbr.convert_backbone({"layer.0.attention.q_proj.bias": torch.ones(1)})


def test_the_head_is_a_three_layer_mlp_on_the_cls_token() -> None:
    torch.manual_seed(0)
    state = {
        "0.weight": torch.randn(512, 1024),
        "0.bias": torch.randn(512),
        "3.weight": torch.randn(256, 512),
        "3.bias": torch.randn(256),
        "6.weight": torch.randn(1, 256),
        "6.bias": torch.randn(1),
    }
    x = torch.randn(2, 1024)
    hidden = (x @ state["0.weight"].T + state["0.bias"]).clamp(min=0)
    hidden = (hidden @ state["3.weight"].T + state["3.bias"]).clamp(min=0)
    want = hidden @ state["6.weight"].T + state["6.bias"]
    with torch.inference_mode():
        torch.testing.assert_close(simlbr.build_head(state)(x), want)


class _Fixed(torch.nn.Module):
    def __init__(self, logit: float) -> None:
        super().__init__()
        self.anchor = torch.nn.Parameter(torch.zeros(1))
        self.logit = torch.tensor([[logit]])
        self.shape: tuple[int, ...] = ()

    def forward(self, images: Any) -> Any:
        self.shape = tuple(images.shape)
        return self.logit


def test_the_pass_scores_the_sigmoid_of_the_logit() -> None:
    p = simlbr.SimLBR(device="cpu")
    assert isinstance(p, Pass)
    model = _Fixed(1.5)
    p._model = model
    result = p.run(_image(100, 80))
    assert result.score == pytest.approx(1 / (1 + np.exp(-1.5)))
    assert result.evidence == {"logit": 1.5}
    assert model.shape == (1, 3, simlbr.SIZE, simlbr.SIZE)


def test_a_tiny_image_abstains() -> None:
    result = simlbr.SimLBR(device="cpu").run(_image(31, 200))
    assert result.score is None
    assert result.abstain_reason == "short side below 32 px"


def test_the_pass_is_registered_with_its_pinned_weights() -> None:
    assert registry.weights_of("simlbr") == simlbr.WEIGHTS
    assert (simlbr.HEADS[simlbr.HEAD], simlbr.BACKBONE) == simlbr.WEIGHTS
