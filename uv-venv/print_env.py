"""Print environment information for UV virtual environment."""
import sys


def main():
    print(f"Python executable: {sys.executable}")
    print(f"Environment manager: UV (uv venv)")


if __name__ == "__main__":
    main()
