.PHONY: setup setup-py setup-ts setup-contracts test test-py test-ts test-contracts lint fmt up down

HAS_FORGE := $(shell command -v forge 2>/dev/null)

setup: setup-py setup-ts setup-contracts

setup-py:
	uv sync --all-packages --all-extras

setup-ts:
	cd executor && npm install

setup-contracts:
ifdef HAS_FORGE
	cd contracts && forge install foundry-rs/forge-std --no-git
else
	@echo "Foundry not found: skipping contracts setup (https://book.getfoundry.sh/getting-started/installation)"
endif

test: test-py test-ts test-contracts

test-py:
	uv run pytest

test-ts:
	cd executor && npm test

test-contracts:
ifdef HAS_FORGE
	cd contracts && forge test
else
	@echo "Foundry not found: skipping contract tests"
endif

lint:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy
	cd executor && npm run typecheck
ifdef HAS_FORGE
	cd contracts && forge fmt --check
endif

fmt:
	uv run ruff check --fix .
	uv run ruff format .
ifdef HAS_FORGE
	cd contracts && forge fmt
endif

up:
	docker compose up -d --build

down:
	docker compose down
