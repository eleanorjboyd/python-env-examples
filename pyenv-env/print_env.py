"""Print environment information for Pyenv environment."""
import sys


def main():
    print(f"Python executable: {sys.executable}")
    print(f"Environment manager: Pyenv")


if __name__ == "__main__":
    main()
