"""The FiSeR pass: preprocessing, the cut network, the kNN rule, the bank and the contract."""

from __future__ import annotations

import io
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

from mpaid.image import LoadedImage, load_image
from mpaid.passes import fiser, registry
from mpaid.passes.base import Pass

torch = pytest.importorskip("torch")
transformers = pytest.importorskip("transformers")

TINY: dict[str, Any] = {
    **fiser.CONFIG,
    "hidden_size": 32,
    "intermediate_size": 64,
    "num_hidden_layers": fiser.LAYER + 2,
    "num_attention_heads": 4,
}


def _image(width: int, height: int, seed: int = 0) -> LoadedImage:
    rgb = np.random.default_rng(seed).integers(0, 256, (height, width, 3), dtype=np.uint8)
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="PNG")
    return load_image(buffer.getvalue())


def _checkpoint() -> tuple[Any, dict[str, Any]]:
    """A tiny random DINOv3 and its state under the checkpoint's names (blocks at ``layer.N``)."""
    torch.manual_seed(0)
    model = transformers.DINOv3ViTModel(transformers.DINOv3ViTConfig(**TINY)).eval()
    for name, value in model.named_parameters():
        if name.endswith("bias"):
            value.data.normal_(0, 0.02)  # fine-tuned biases are not zero
    state = {k.removeprefix("model."): v.clone() for k, v in model.state_dict().items()}
    return model, state


def _bank(rows: int = 60, width: int = 32, seed: int = 1) -> fiser.Bank:
    rng = np.random.default_rng(seed)
    embeddings = rng.normal(size=(rows, width)).astype(np.float32)
    embeddings /= np.linalg.norm(embeddings, axis=1, keepdims=True)
    return fiser.Bank(embeddings, (np.arange(rows) % 2).astype(np.int8))


def test_preprocess_matches_the_repos_image_processor() -> None:
    processor = transformers.DINOv3ViTImageProcessor(
        size={"height": 224, "width": 224},
        resample=2,
        image_mean=list(fiser.MEAN),
        image_std=list(fiser.STD),
        do_resize=True,
        do_rescale=True,
        do_normalize=True,
    )
    for width, height in ((500, 333), (224, 224), (97, 160)):
        image = _image(width, height)
        expected = processor(images=image.pil(), return_tensors="pt")["pixel_values"]
        got = fiser.preprocess(image.rgb)
        assert got.shape == (1, 3, 224, 224)
        assert torch.allclose(got, expected, atol=1e-5)


def test_the_cut_network_gives_the_normalized_cls_of_hidden_state_18() -> None:
    model, state = _checkpoint()
    pixels = torch.randn(2, 3, 64, 48)
    with torch.inference_mode():
        hidden = model(pixels, output_hidden_states=True).hidden_states
    expected = torch.nn.functional.normalize(hidden[fiser.LAYER][:, 0], dim=-1)
    cut = fiser.build_model(fiser.model_state(state), TINY)
    assert len(cut.model.layer) == fiser.LAYER
    got = fiser.embed(cut, pixels)
    assert torch.allclose(got, expected, atol=1e-5)
    assert torch.allclose(got.norm(dim=-1), torch.ones(2))


def test_knn_rule_is_upstreams_legacy_rule() -> None:
    similarities = np.array([0.9, 0.8, 0.5, 0.2], dtype=np.float32)
    labels = np.array([1, 0, 1, 1], dtype=np.int8)
    delta = 0.05 * (0.8 - (0.9 + 0.5 + 0.2))
    assert fiser.knn_probability(similarities, labels) == pytest.approx(1 / (1 + np.exp(delta)))
    assert fiser.knn_probability(similarities, np.ones(4, dtype=np.int8)) > 0.5
    assert fiser.knn_probability(similarities, np.zeros(4, dtype=np.int8)) < 0.5


def test_bank_returns_the_k_nearest_rows_nearest_first() -> None:
    bank = _bank()
    query = bank.embeddings[7]
    similarities, labels = bank.neighbours(query)
    order = np.argsort(-(bank.embeddings @ query), kind="stable")[: fiser.K]
    assert len(similarities) == fiser.K
    assert similarities[0] == pytest.approx(1.0)
    assert np.all(np.diff(similarities) <= 0)
    assert labels.tolist() == bank.labels[order].tolist()


def test_bank_needs_both_classes_and_enough_rows() -> None:
    rows = np.eye(30, 8, dtype=np.float32)
    with pytest.raises(ValueError, match="both"):
        fiser.Bank(rows, np.zeros(30, dtype=np.int8))
    with pytest.raises(ValueError, match="at least K"):
        fiser.Bank(rows[:10], (np.arange(10) % 2).astype(np.int8))


def test_bank_load_checks_its_file_and_recipe(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match="mpaid fetch fiser"):
        fiser.Bank.load(tmp_path / "missing.npz")
    bank = _bank()
    good = tmp_path / "good.npz"
    np.savez(
        good, embeddings=bank.embeddings, labels=bank.labels, recipe=np.array(fiser.recipe_id())
    )
    assert fiser.Bank.load(good).embeddings.shape == bank.embeddings.shape
    stale = tmp_path / "stale.npz"
    np.savez(stale, embeddings=bank.embeddings, labels=bank.labels, recipe=np.array("other"))
    with pytest.raises(ValueError, match="built as"):
        fiser.Bank.load(stale)


def test_bank_path_names_split_track_and_benchmark() -> None:
    path = fiser.bank_path()
    assert path.parent.name == "fiser-bank"
    assert path.name == f"fiser-bank-train-clean-{fiser.BANK_BENCHMARK}.npz" == fiser.BANK_FILE
    assert fiser.BANK_SPLIT == "train"


def test_pass_contract_and_registration() -> None:
    assert "fiser" in registry.PASSES
    assert registry.weights_of("fiser") == fiser.WEIGHTS
    _, state = _checkpoint()
    detector = fiser.FiSeR(device="cpu", bank=_bank())
    detector._model = fiser.build_model(fiser.model_state(state), TINY)
    assert isinstance(detector, Pass)
    result = detector.run(_image(120, 90))
    assert result.pass_id == "fiser"
    assert result.score is not None
    assert 0.0 < result.score < 1.0
    assert result.evidence["k"] == fiser.K
    neighbours = result.evidence["ai_neighbours"]
    assert isinstance(neighbours, int)
    assert 0 <= neighbours <= fiser.K
    small = detector.run(_image(20, 200))
    assert small.score is None
    assert small.abstain_reason is not None


def test_the_published_bank_is_fetched_with_the_encoder(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    from mpaid import paths
    from mpaid.weights import WeightsError

    assert fiser.WEIGHTS == (fiser.ENCODER, fiser.BANK)
    assert fiser.BANK.filename in fiser.BANK.url
    monkeypatch.setenv(paths.DATA_ROOT_ENV_VAR, str(tmp_path))
    with pytest.raises(WeightsError, match="missing"):
        fiser.Bank.load()


def test_the_bank_holds_only_datasets_that_allow_sharing_it() -> None:
    assert set(fiser.BANK_DATASETS).isdisjoint({"raise-1k", "treasure-2026", "genimage-sd14-test"})
    assert fiser.recipe_id().endswith("+".join(fiser.BANK_DATASETS))
