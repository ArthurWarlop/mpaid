# MPAID developer commands. Run `make help` for the list.
.DEFAULT_GOAL := help
UV ?= uv

.PHONY: help install install-ml lint fmt typecheck unit test eval gate clean

help: ## List the targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z_-]+:.*## / {printf "  %-11s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Create or refresh the dev environment and install the git hooks
	$(UV) sync
	$(UV) run pre-commit install

install-ml: ## Same as install, plus PyTorch (the `ml` extra)
	$(UV) sync --extra ml
	$(UV) run pre-commit install

lint: ## Ruff lint and format check
	$(UV) run ruff check .
	$(UV) run ruff format --check .

fmt: ## Apply safe lint fixes and format
	$(UV) run ruff check --fix .
	$(UV) run ruff format .

typecheck: ## Pyright (strict on src/)
	$(UV) run pyright

unit: ## Unit tests only (skips network and slow tests)
	$(UV) run pytest -m "not network and not slow"

test: lint typecheck unit ## Everything CI runs on a PR: lint, types, unit tests

eval: ## Evaluate on val through the score cache (Phase 3)
	@echo "make eval: needs the score cache (next Phase 3 step). Until then, evaluate a scores file: uv run python scripts/evaluate.py SCORES.parquet --detector NAME" >&2; exit 2

gate: ## Run the merge gate against main (Phase 3)
	@echo "make gate: not implemented yet; the merge gate arrives in Phase 3 (docs/PLAN.md)." >&2; exit 2

clean: ## Remove caches and build outputs (never touches the data root)
	rm -rf .pytest_cache .ruff_cache build dist
	find . -name __pycache__ -type d -not -path "./.venv/*" -prune -exec rm -rf {} +
