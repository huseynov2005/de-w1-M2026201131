"""Bütün boru hattını bir əmr ilə işə salır.

İstifadə: python src/run_all.py <ID>
"""
import subprocess
import sys

from config import ROOT

STEPS = [
    "prepare_data.py",
    "03_stream.py",
    "04_formats.py",
    "05_methods.py",
]


def main(sid: int) -> None:
    for step in STEPS:
        print(f"\n=== {step} ===", flush=True)
        subprocess.run([sys.executable, str(ROOT / "src" / step), str(sid)],
                       check=True)


if __name__ == "__main__":
    main(int(sys.argv[1]))
