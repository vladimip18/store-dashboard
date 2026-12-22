from __future__ import annotations

import os
import sys
from pathlib import Path


def load_local_env(path: Path = Path(".env")) -> None:
    """Load simple KEY=value pairs without replacing existing environment values."""
    if not path.is_file():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        if key:
            os.environ.setdefault(key, value)


def main() -> int:
    load_local_env()

    app_name = os.getenv("APP_NAME")
    api_key = os.getenv("API_KEY")

    missing = [name for name, value in (("APP_NAME", app_name), ("API_KEY", api_key)) if not value]
    if missing:
        print(
            "Configuration error: missing required setting(s): "
            + ", ".join(missing)
            + ". Copy .env.example to .env and fill in the values."
        )
        return 1

    print(f"Application: {app_name}")
    print(f"API_KEY loaded: {bool(api_key)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
