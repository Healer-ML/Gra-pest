"""Check whether the public reference environment is available.

This script intentionally does not import or execute the unreleased Gra-pest
implementation.
"""

from importlib import import_module
from platform import python_version


PACKAGES = ("torch", "torchvision", "transformers", "numpy", "PIL", "yaml")


def main() -> None:
    print(f"Python: {python_version()}")
    missing = []
    for name in PACKAGES:
        try:
            package = import_module(name)
            print(f"{name}: {getattr(package, '__version__', 'installed')}")
        except ImportError:
            missing.append(name)
            print(f"{name}: MISSING")
    if missing:
        raise SystemExit("Install the missing packages with: pip install -r requirements.txt")


if __name__ == "__main__":
    main()
