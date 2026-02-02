# Poetry Environment

This folder demonstrates using [Poetry](https://python-poetry.org/) for dependency management.

## Prerequisites

Install Poetry:
```bash
# macOS/Linux
curl -sSL https://install.python-poetry.org | python3 -

# Or with pip
pip install poetry
```

## Setup

```bash
# Install dependencies and create virtual environment
poetry install

# Activate the virtual environment (Poetry 2.0+)
# Get the activation command
poetry env activate

# Or on macOS/Linux, activate directly
source $(poetry env info --path)/bin/activate
```

## Usage

```bash
# Run commands using poetry run (recommended)
poetry run python print_env.py

# Or if you've activated the environment
python print_env.py
```

## Notes

- Poetry manages dependencies via `pyproject.toml`
- Creates isolated virtual environments automatically
- Generates a `poetry.lock` file for reproducible builds
- Great for library development and publishing to PyPI
