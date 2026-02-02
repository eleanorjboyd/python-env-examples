# Pyenv Environment

This folder demonstrates using [pyenv](https://github.com/pyenv/pyenv) for Python version management.

## Prerequisites

Install pyenv:
```bash
# macOS (with Homebrew)
brew install pyenv

# Linux
curl https://pyenv.run | bash
```

Add to your shell profile (~/.bashrc, ~/.zshrc, etc.):
```bash
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"
```

## Setup

```bash
# Install a specific Python version
pyenv install 3.11.0

# Set local Python version for this directory
pyenv local 3.11.0
```

## Usage

```bash
# Verify the Python version
python --version

# Run the script
python print_env.py
```

## Notes

- pyenv manages multiple Python versions on your system
- Uses `.python-version` file to set per-directory Python version
- Does not manage virtual environments (use with pyenv-virtualenv for that)
- Useful when you need different Python versions for different projects
