"""Layihənin ümumi yolları və sabitləri."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)


def csv_path(sid: int) -> Path:
    """Fərdi CSV faylının yolu."""
    return DATA / f"sales_{sid}.csv"


def out_path(name: str) -> Path:
    """Ölçmə nəticələrinin yazıldığı yer (data/ içində, git-ə getmir)."""
    return DATA / name
