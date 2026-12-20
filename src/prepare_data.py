"""Müəllimin generatorunu öz ID ilə işə salır və CSV-ni data/ qovluğuna köçürür.

İstifadə: python src/prepare_data.py <ID>
"""
import os
import shutil
import subprocess
import sys

from config import ROOT, DATA, csv_path


def main(sid: int) -> None:
    generated = ROOT / f"sales_{sid}.csv"
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    subprocess.run([sys.executable, str(ROOT / "gen_w1.py"), str(sid)],
                   cwd=ROOT, check=True, env=env)

    target = csv_path(sid)
    if generated.resolve() != target.resolve():
        DATA.mkdir(exist_ok=True)
        shutil.move(str(generated), str(target))

    n_lines = sum(1 for _ in target.open(encoding="utf-8")) - 1
    size_mb = target.stat().st_size / 1024 / 1024
    print(f"ID={sid} | sətir={n_lines:,} | ölçü={size_mb:.2f} MB | {target}")


if __name__ == "__main__":
    main(int(sys.argv[1]))
