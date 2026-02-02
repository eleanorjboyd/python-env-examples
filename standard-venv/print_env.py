"""Print environment information for standard venv."""
import sys


def get_env_info():
    """Return environment information as a dictionary."""
    return {
        "executable": sys.executable,
        "manager": "Standard venv (python -m venv)"
    }


def main():
    info = get_env_info()
    print(f"Python executable: {info['executable']}")
    print(f"Environment manager: {info['manager']}")


if __name__ == "__main__":
    main()
