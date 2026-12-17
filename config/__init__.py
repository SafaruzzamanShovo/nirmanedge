import os


def settings_module() -> str:
    """Vercel marks its builds and functions. Everything else is local unless told otherwise."""
    return "config.vercel" if os.environ.get("VERCEL") else "config.settings"
