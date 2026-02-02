# UV Virtual Environment

This folder demonstrates using a virtual environment created with [uv](https://github.com/astral-sh/uv).

## Prerequisites

Install uv:
```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or with pip
pip install uv
```

## Setup

```bash
# Create the virtual environment and install dependencies
uv venv
uv pip install -e .

# Or use uv sync for pyproject.toml
uv sync
```

## Activation

```bash
# macOS/Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

## Usage

```bash
# Run the script
python print_env.py
```

## Notes

- uv is a fast Python package installer and resolver written in Rust
- Uses `pyproject.toml` for dependency management
- Significantly faster than pip for package installation
