"""Load environment variables from the project-root .env file."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

_dotenv_loaded = False


def load_project_env() -> bool:
    """Load .env from project root. Safe to call multiple times."""
    global _dotenv_loaded
    if not _dotenv_loaded:
        _dotenv_loaded = load_dotenv(ENV_PATH, override=False)
    return _dotenv_loaded


def get_env(name: str, default: str | None = None) -> str | None:
    """Return an environment variable after ensuring .env is loaded."""
    load_project_env()
    value = os.getenv(name, default)
    if value is not None:
        value = value.strip()
    return value or default


def debug_env_status() -> None:
    """Temporary debug output for .env loading (does not print secret values)."""
    load_project_env()
    print(f"[env] project root: {PROJECT_ROOT}")
    print(f"[env] .env path: {ENV_PATH}")
    print(f"[env] .env file exists: {ENV_PATH.is_file()}")
    print(f"[env] load_dotenv succeeded: {_dotenv_loaded}")
    print(f"[env] OPENWEATHER_API_KEY set: {bool(get_env('OPENWEATHER_API_KEY'))}")
    gemini_key = get_env("GEMINI_API_KEY")
    print(f"[env] GEMINI_API_KEY set: {bool(gemini_key)}")
    if gemini_key:
        if gemini_key.startswith("AIza"):
            key_format = "AIza (legacy standard key)"
        elif gemini_key.startswith("AQ."):
            key_format = "AQ. (auth key - use google-genai SDK)"
        else:
            key_format = "unknown format"
        print(f"[env] GEMINI_API_KEY format: {key_format}")
