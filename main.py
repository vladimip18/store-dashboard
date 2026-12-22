from __future__ import annotations

import os
import sys

from dotenv import load_dotenv


def main() -> int:
    load_dotenv()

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
