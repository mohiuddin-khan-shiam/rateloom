"""Allow execution via `python -m rateloom`."""

from rateloom.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
