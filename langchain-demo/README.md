# LangChain Demo

A demo project using LangChain with UV package manager.

## Prerequisites

- Python 3.11+
- [UV](https://docs.astral.sh/uv/) package manager
- OpenAI API key

## Getting Started

### 1. Install UV (if not installed)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or with Homebrew
brew install uv
```

### 2. Clone and Setup

```bash
cd langchain-demo

# Sync dependencies (creates venv automatically)
uv sync
```

### 3. Configure Environment

```bash
# Create .env file
cp .env.example .env

# Edit .env and add your OpenAI API key
```

### 4. Run the Project

```bash
# Using make
make run

# Or directly with UV
uv run python main.py
```

## Available Commands

Use `make help` to see all available commands, or run them directly:

| Command | Description |
|---------|-------------|
| `make run` | Run the main application |
| `make test` | Run tests |
| `make lint` | Run linter (ruff) |
| `make format` | Format code |
| `make sync` | Sync dependencies |
| `make clean` | Clean cache files |

## Project Structure

```
langchain-demo/
├── main.py           # Main application entry point
├── pyproject.toml    # Project dependencies and config
├── Makefile          # Task runner commands
├── .env.example      # Environment template
└── README.md
```
