# Standard Virtual Environment (venv)

This folder demonstrates using Python's built-in `venv` module with pytest.

## Setup

```bash
# Create the virtual environment
python -m venv .venv

# Activate it (macOS/Linux)
source .venv/bin/activate

# Activate it (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Run the script
python print_env.py

# Run the tests
pytest
```

## Notes

- Uses Python's built-in `venv` module
- Dependencies managed via `requirements.txt`
- Includes pytest for testing
