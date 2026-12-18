# MPAID developer commands. Run `make help` for the list.
.DEFAULT_GOAL := help
UV ?= uv

.PHONY: help install install-ml install-mllm lint fmt typecheck unit test eval gate clean

help: ## List the targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z_-]+:.*## / {printf "  %-11s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Create or refresh the dev environment and install the git hooks
	$(UV) sync
	$(UV) run pre-commit install

install-ml: ## Same as install, plus the `ml`, `provenance` and `watermark` extras
	$(UV) sync --extra ml --extra provenance --extra watermark
	$(UV) run pre-commit install

install-mllm: ## Same as install-ml, plus the `mllm` extra (MLX; Apple silicon only)
	$(UV) sync --extra ml --extra provenance --extra watermark --extra mllm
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

eval: ## Score the default passes on val, write their reports and the gate's score parquets
	$(UV) run python scripts/run_eval.py --scores $(EVAL_ARGS)

gate: ## Merge gate: make gate BASELINE=base.parquet CANDIDATE=cand.parquet (val, robust track)
	$(UV) run python scripts/gate.py --baseline $(BASELINE) --candidate $(CANDIDATE)

clean: ## Remove caches and build outputs (never touches the data root)
	rm -rf .pytest_cache .ruff_cache build dist
	find . -name __pycache__ -type d -not -path "./.venv/*" -prune -exec rm -rf {} +
