"""The PatchCraft pass: the texture mosaics, the checkpoint, the model, the pass contract."""

from __future__ import annotations

import io
import math
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import patchcraft as pc
from mpaid.passes import registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")

P, B, L = pc.PATCH, pc.BLOCKS, pc.LOAD


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def _cells(mosaic: Any) -> list[Any]:
    return [mosaic[:, r * P : (r + 1) * P, c * P : (c + 1) * P] for r in range(B) for c in range(B)]


def test_texture_sums_the_four_neighbour_differences() -> None:
    crop = torch.zeros(3, 4, 4)
    crop[0, 1, 1] = 1.0  # one bright pixel in one channel
    # 4 horizontal/vertical neighbours and 4 diagonal ones, each differing by 1
    assert pc.texture(crop) == pytest.approx(8.0)
    assert pc.texture(torch.full((3, 5, 5), 0.3)) == 0.0


def test_the_poor_mosaic_holds_the_flat_crops_and_the_rich_one_the_busy_crops() -> None:
    rgb = np.full((L, 2 * L, 3), 128, dtype=np.uint8)
    rgb[:, L:] = np.random.default_rng(1).integers(0, 256, (L, L, 3), dtype=np.uint8)
    pair = pc.mosaics(rgb)
    assert tuple(pair.shape) == (2, 3, L, L)
    poor = [pc.texture(cell) for cell in _cells(pair[0])]
    rich = [pc.texture(cell) for cell in _cells(pair[1])]
    assert poor == sorted(poor)  # ascending, row by row
    assert rich == sorted(rich, reverse=True)  # descending, row by row
    assert max(poor) <= min(rich)
    assert poor[0] == 0.0  # a crop of the flat half
    assert rich[-1] > 0.0


def test_the_mosaics_are_reproducible_and_depend_on_the_seed() -> None:
    rgb = np.random.default_rng(2).integers(0, 256, (300, 400, 3), dtype=np.uint8)
    assert torch.equal(pc.mosaics(rgb), pc.mosaics(rgb))
    assert not torch.equal(pc.mosaics(rgb, seed=1), pc.mosaics(rgb))


def test_a_32_px_image_fills_both_mosaics_with_itself() -> None:
    rgb = np.random.default_rng(3).integers(0, 256, (P, P, 3), dtype=np.uint8)
    pair = pc.mosaics(rgb)
    whole = torch.from_numpy(rgb.transpose(2, 0, 1).copy()).float() / 255.0
    assert all(torch.equal(cell, whole) for cell in _cells(pair[0]) + _cells(pair[1]))
    with pytest.raises(ValueError, match="smaller than one"):
        pc.mosaics(rgb[: P - 1])


def test_the_checkpoint_must_hold_a_state_dict_of_tensors() -> None:
    with pytest.raises(ValueError, match="no 'netC'"):
        pc.state_dict({"model": {}})
    with pytest.raises(ValueError, match="not a tensor"):
        pc.state_dict({"netC": {"module.w": 1.0}})
    state = pc.state_dict({"netC": {"module.fc2.bias": torch.zeros(1)}})
    assert list(state) == ["fc2.bias"]


def _random_state() -> dict[str, Any]:
    torch.manual_seed(0)
    names = {
        "group1.hpf.weight": (pc.FILTERS, 1, 5, 5),
        "group1_b.0.weight": (32, 3 * pc.FILTERS, 3, 3),
        "group1_b.0.bias": (32,),
        "fc2.weight": (1, 32),
        "fc2.bias": (1,),
    }
    state = {k: torch.randn(shape) * 0.1 for k, shape in names.items()}

    def bn(prefix: str) -> None:
        state[f"{prefix}.weight"] = torch.ones(32)
        state[f"{prefix}.bias"] = torch.zeros(32)
        state[f"{prefix}.running_mean"] = torch.zeros(32)
        state[f"{prefix}.running_var"] = torch.ones(32)
        state[f"{prefix}.num_batches_tracked"] = torch.tensor(0)

    bn("group1_b.1")
    for group, convs in (("group2", 4), ("group3", 2), ("group4", 2), ("group5", 2)):
        for k in range(convs):
            state[f"{group}.{3 * k}.weight"] = torch.randn(32, 32, 3, 3) * 0.1
            state[f"{group}.{3 * k}.bias"] = torch.zeros(32)
            bn(f"{group}.{3 * k + 1}")
    return state


def test_the_model_takes_the_upstream_state_dict_strictly() -> None:
    state = _random_state()
    assert len(state) == 80  # as in RPTC.pth
    model = pc.build_model(state)
    assert not model.training
    pair = pc.mosaics(np.random.default_rng(4).integers(0, 256, (L, L, 3), dtype=np.uint8))
    with torch.inference_mode():
        out = model(pair.unsqueeze(0))
    assert tuple(out.shape) == (1, 1)
    with pytest.raises(RuntimeError, match="Unexpected key"):
        pc.build_model({**state, "extra": torch.zeros(1)})
    with pytest.raises(RuntimeError, match="Missing key"):
        pc.build_model({k: v for k, v in state.items() if k != "fc2.bias"})


def test_the_filters_see_each_colour_channel_on_its_own() -> None:
    state = _random_state()
    model = pc.build_model(state)
    mosaic = torch.zeros(1, 3, 8, 8)
    mosaic[0, 1, 4, 4] = 1.0  # green only
    maps = model.get_submodule("group1.hpf")(mosaic.reshape(-1, 1, 8, 8)).reshape(
        1, 3 * pc.FILTERS, 8, 8
    )
    assert maps[0, : pc.FILTERS].abs().sum() == 0  # red block untouched
    assert maps[0, pc.FILTERS : 2 * pc.FILTERS].abs().sum() > 0


class _Fixed(torch.nn.Module):
    def __init__(self, logit: float) -> None:
        super().__init__()
        self.anchor = torch.nn.Parameter(torch.zeros(1))
        self.logit = logit
        self.seen: list[Any] = []

    def forward(self, pair: Any) -> Any:
        self.seen.append(pair)
        return torch.tensor([[self.logit]])


def test_the_pass_scores_the_sigmoid_of_the_logit() -> None:
    p = pc.PatchCraft(device="cpu")
    assert isinstance(p, Pass)
    model = _Fixed(1.5)
    p._model = model
    result = p.run(_image(300, 200))
    assert result.score == pytest.approx(1.0 / (1.0 + math.exp(-1.5)))
    assert result.evidence == {"logit": 1.5}
    assert tuple(model.seen[0].shape) == (1, 2, 3, L, L)


def test_a_tiny_image_abstains() -> None:
    result = pc.PatchCraft(device="cpu").run(_image(31, 200))
    assert result.score is None
    assert result.abstain_reason == "short side below 32 px"


def test_the_pass_is_registered_with_its_pinned_checkpoint() -> None:
    assert registry.weights_of("patchcraft") == pc.WEIGHTS
    assert "patchcraft" in registry.DEFAULT
    assert [w.filename for w in pc.WEIGHTS] == ["RPTC.pth"]
    assert pc.CROPS == 192
    assert (P, B) == (32, 8)
