"""Print environment information for Pipenv environment."""
import sys


def main():
    print(f"Python executable: {sys.executable}")
    print(f"Environment manager: Pipenv")


if __name__ == "__main__":
    main()
