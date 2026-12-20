"""Tapşırıq 5: eyni aqreqasiyanın 3 üsulu və müqayisəsi.

İstifadə: python src/05_methods.py <ID>
"""
import json
import sys
import time
import tracemalloc
from collections import defaultdict

import duckdb
import pandas as pd

from agg import aggregate_generator, as_dict
from config import csv_path, out_path

CHUNKSIZE = 100_000


def aggregate_pandas(sid: int) -> dict:
    totals = defaultdict(float)
    fixed = 0
    tracemalloc.start()
    t0 = time.perf_counter()
    for chunk in pd.read_csv(csv_path(sid), dtype={"amount": str},
                             chunksize=CHUNKSIZE, encoding="utf-8"):
        amt = chunk["amount"].str.replace(",", ".", regex=False).astype(float)
        fixed += int(chunk["amount"].str.contains(",", regex=False).sum())
        part = chunk.assign(_amount=amt).groupby(["category", "store"])["_amount"].sum()
        for (cat, store), value in part.items():
            totals[(cat, store)] += value
    seconds = time.perf_counter() - t0
    _, peak_mb = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return {
        "method": f"pandas (chunksize={CHUNKSIZE:,})",
        "seconds": seconds,
        "peak_mb": peak_mb / 1024 / 1024,
        "fixed": fixed,
        "totals": dict(totals),
    }


def aggregate_duckdb(sid: int) -> dict:
    con = duckdb.connect()
    path = str(csv_path(sid)).replace("'", "''")
    sql = f"""
        SELECT category, store,
               SUM(CAST(REPLACE(CAST(amount AS VARCHAR), ',', '.') AS DOUBLE)) AS total
        FROM read_csv_auto('{path}', header = true)
        GROUP BY 1, 2
    """
    tracemalloc.start()
    t0 = time.perf_counter()
    rows = con.execute(sql).fetchall()
    seconds = time.perf_counter() - t0
    _, peak_mb = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    con.close()
    return {
        "method": "DuckDB (read_csv_auto + SQL GROUP BY)",
        "seconds": seconds,
        "peak_mb": peak_mb / 1024 / 1024,
        "totals": {(c, s): v for c, s, v in rows},
    }


def main(sid: int) -> None:
    gen = aggregate_generator(sid)
    pan = aggregate_pandas(sid)
    duck = aggregate_duckdb(sid)

    maps = {
        "generator": as_dict(gen),
        "pandas": pan["totals"],
        "duckdb": duck["totals"],
    }
    comparisons = {}
    names = list(maps)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            keys = set(maps[a]) | set(maps[b])
            diff = max(abs(maps[a].get(k, 0.0) - maps[b].get(k, 0.0)) for k in keys)
            comparisons[f"{a} vs {b}"] = {
                "max_abs_diff": round(diff, 6),
                "same_groups": set(maps[a]) == set(maps[b]),
            }

    result = {
        "id": sid,
        "methods": [
            {
                "method": gen["method"],
                "seconds": gen["seconds"],
                "peak_mb": gen["peak_mb"],
                "rows": gen["rows"],
                "fixed": gen["fixed"],
            },
            {
                "method": pan["method"],
                "seconds": pan["seconds"],
                "peak_mb": pan["peak_mb"],
                "rows": None,
                "fixed": pan["fixed"],
            },
            {
                "method": duck["method"],
                "seconds": duck["seconds"],
                "peak_mb": duck["peak_mb"],
                "rows": None,
                "fixed": None,
            },
        ],
        "comparisons": comparisons,
        "all_equal": all(v["max_abs_diff"] < 0.01 and v["same_groups"]
                         for v in comparisons.values()),
    }

    out = out_path("methods_results.json")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print(f"→ {out}")


if __name__ == "__main__":
    main(int(sys.argv[1]))
