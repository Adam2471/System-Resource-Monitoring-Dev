# src/ui/styles/theme_loader.py
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def load_theme(theme_name: str) -> str:
    theme_file = BASE_DIR / f"{theme_name}.qss"

    if not theme_file.exists():
        return ""

    return theme_file.read_text(encoding="utf-8")
