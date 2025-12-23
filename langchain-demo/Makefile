.PHONY: help run test lint format sync clean

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

run: ## Run the main application
	uv run python main.py

test: ## Run tests with pytest
	uv run pytest

lint: ## Run linter (ruff check)
	uv run ruff check .

format: ## Format code with ruff
	uv run ruff format .

sync: ## Sync dependencies
	uv sync

clean: ## Clean cache files
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
