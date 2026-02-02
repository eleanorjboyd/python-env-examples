"""Print environment information for Poetry environment."""
import sys


def main():
    print(f"Python executable: {sys.executable}")
    print(f"Environment manager: Poetry")


if __name__ == "__main__":
    main()
