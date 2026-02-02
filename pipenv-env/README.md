# Pipenv Environment

This folder demonstrates using [Pipenv](https://pipenv.pypa.io/) for dependency management.

## Prerequisites

Install Pipenv:
```bash
pip install pipenv
```

## Setup

```bash
# Install dependencies and create virtual environment
pipenv install

# Activate the virtual environment
pipenv shell
```

## Usage

```bash
# Run the script (inside pipenv shell)
python print_env.py

# Or run without activating
pipenv run python print_env.py
```

## Notes

- Pipenv combines `pip` and `virtualenv` into one tool
- Uses `Pipfile` and `Pipfile.lock` for dependency management
- Automatically creates and manages a virtual environment
- Good for application development (not recommended for libraries)
