# Conda Environment

This folder demonstrates using a Conda environment with pytest.

## Prerequisites

Install Conda (Anaconda or Miniconda):
- [Miniconda](https://docs.conda.io/en/latest/miniconda.html) (recommended)
- [Anaconda](https://www.anaconda.com/products/distribution)

## Setup

```bash
# Create the environment from the environment.yml file
conda env create -f environment.yml

# Activate the environment
conda activate conda-example
```

## Usage

```bash
# Run the script
python print_env.py

# Run the tests
pytest
```

## Deactivation

```bash
conda deactivate
```

## Notes

- Conda manages both Python and non-Python dependencies
- Environment defined in `environment.yml`
- Great for data science projects with complex dependencies
