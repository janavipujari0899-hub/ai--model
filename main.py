import sys
from pathlib import Path


SMARTCART_ROOT = Path(__file__).resolve().parent / "AI-SmartCart"
if not SMARTCART_ROOT.is_dir():
    raise RuntimeError(f"AI SmartCart project folder was not found: {SMARTCART_ROOT}")

sys.path.insert(0, str(SMARTCART_ROOT))

from backend.main import app

__all__ = ["app"]
