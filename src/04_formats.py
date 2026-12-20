"""Tapşırıq 4: CSV → JSON Lines / Parquet(snappy) / Parquet(zstd).

Hər format üçün 3 ölçmənin MEDIAN-ı: yazma, tam oxuma, yalnız amount oxuma.
İstifadə: python src/04_formats.py <ID>
"""
import csv
import json
import statistics
import sys
import time

import pandas as pd
import pyarrow.parquet as pq

from agg import parse_amount
from config import csv_path, out_path

REPS = 3


def clean_frame(src) -> pd.DataFrame:
    """amount sütununu rəqəmə çevirir; vergül onluq ayırıcıdır."""
    df = pd.read_csv(src, dtype={"amount": str}, encoding="utf-8")
    df["amount"] = df["amount"].str.replace(",", ".", regex=False).astype(float)
    return df


def write_jsonl(src, dst) -> None:
    with src.open(encoding="utf-8", newline="") as fin, \
            dst.open("w", encoding="utf-8", newline="") as fout:
        for row in csv.DictReader(fin):
            fout.write(json.dumps(row, ensure_ascii=False) + "\n")


def read_all_jsonl(path) -> int:
    count = 0
    with path.open(encoding="utf-8") as f:
        for line in f:
            json.loads(line)
            count += 1
    return count


def read_amount_jsonl(path) -> float:
    total = 0.0
    with path.open(encoding="utf-8") as f:
        for line in f:
            total += parse_amount(json.loads(line)["amount"])[0]
    return total


def read_all_csv(path) -> int:
    with path.open(encoding="utf-8", newline="") as f:
        return sum(1 for _ in csv.reader(f)) - 1


def read_amount_csv(path) -> float:
    total = 0.0
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            total += parse_amount(row[3])[0]
    return total


def median_time(fn, *args) -> float:
    samples = []
    for _ in range(REPS):
        t0 = time.perf_counter()
        fn(*args)
        samples.append(time.perf_counter() - t0)
    return statistics.median(samples)


def main(sid: int) -> None:
    src = csv_path(sid)
    jsonl = out_path(f"sales_{sid}.jsonl")
    snappy = out_path(f"sales_{sid}_snappy.parquet")
    zstd = out_path(f"sales_{sid}_zstd.parquet")

    print("JSON Lines yazılır...")
    write_jsonl(src, jsonl)

    print("DataFrame hazırlanır (amount → double)...")
    df = clean_frame(src)
    print("Parquet (snappy) yazılır...")
    df.to_parquet(snappy, engine="pyarrow", compression="snappy", index=False)
    print("Parquet (zstd) yazılır...")
    df.to_parquet(zstd, engine="pyarrow", compression="zstd", index=False)

    specs = {
        "CSV": {
            "path": src,
            "write": None,
            "full": (read_all_csv, src),
            "amount": (read_amount_csv, src),
        },
        "JSON Lines": {
            "path": jsonl,
            "write": (lambda p: write_jsonl(src, p), jsonl),
            "full": (read_all_jsonl, jsonl),
            "amount": (read_amount_jsonl, jsonl),
        },
        "Parquet (snappy)": {
            "path": snappy,
            "write": (lambda p: df.to_parquet(
                p, engine="pyarrow", compression="snappy", index=False), snappy),
            "full": (lambda p: pq.read_table(p), snappy),
            "amount": (lambda p: pq.read_table(p, columns=["amount"]), snappy),
        },
        "Parquet (zstd)": {
            "path": zstd,
            "write": (lambda p: df.to_parquet(
                p, engine="pyarrow", compression="zstd", index=False), zstd),
            "full": (lambda p: pq.read_table(p), zstd),
            "amount": (lambda p: pq.read_table(p, columns=["amount"]), zstd),
        },
    }

    results = []
    for name, spec in specs.items():
        print(f"Ölçülür: {name}")
        row = {
            "format": name,
            "size_mb": round(spec["path"].stat().st_size / 1024 / 1024, 3),
            "write_s": round(median_time(*spec["write"]), 4) if spec["write"] else None,
            "full_read_s": round(median_time(*spec["full"]), 4),
            "amount_read_s": round(median_time(*spec["amount"]), 4),
        }
        results.append(row)

    out = out_path("formats_results.json")
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(results, ensure_ascii=False, indent=2))
    print(f"→ {out}")


if __name__ == "__main__":
    main(int(sys.argv[1]))
