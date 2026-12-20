"""Sətir-sətir oxuma, ədədə çevirmə və kateqoriya × mağaza aqreqasiyası.

Bu modul 3-cü və 5-ci tapşırıqlar tərəfindən istifadə olunur.
"""
import csv
import time
import tracemalloc
from collections import defaultdict

from config import csv_path


def parse_amount(raw: str):
    """(dəyər, növ) qaytarır. növ: ok | comma_fixed | invalid."""
    try:
        return float(raw), "ok"
    except ValueError:
        pass
    if "," in raw:
        try:
            return float(raw.replace(",", ".")), "comma_fixed"
        except ValueError:
            return None, "invalid"
    return None, "invalid"


def aggregate_generator(sid: int) -> dict:
    """CSV-ni pandas olmadan, sətir-sətir oxuyub aqreqasiya edir."""
    totals = defaultdict(float)
    rows = bad_raw = fixed = invalid = 0
    fixed_sum = 0.0

    tracemalloc.start()
    t0 = time.perf_counter()
    with csv_path(sid).open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            rows += 1
            if len(row) < 4:
                invalid += 1
                continue
            value, kind = parse_amount(row[3])
            if kind == "invalid":
                invalid += 1
                continue
            if kind == "comma_fixed":
                fixed += 1
                fixed_sum += value
            bad_raw += 1 if kind != "ok" else 0
            totals[(row[1], row[2])] += value
    elapsed = time.perf_counter() - t0
    _, peak_mb = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    grand_total = sum(totals.values())
    return {
        "method": "generator (csv.reader)",
        "header": header,
        "rows": rows,
        "groups": len(totals),
        "bad_raw": bad_raw,
        "fixed": fixed,
        "invalid": invalid,
        "fixed_sum": fixed_sum,
        "grand_total": grand_total,
        "fixed_impact_pct": (fixed_sum / grand_total * 100) if grand_total else 0.0,
        "seconds": elapsed,
        "peak_mb": peak_mb / 1024 / 1024,
        "totals": [
            {"category": c, "store": s, "amount": round(v, 2)}
            for (c, s), v in sorted(totals.items())
        ],
    }


def as_dict(result: dict) -> dict:
    """Müqayisə üçün {(category, store): amount} lüğəti."""
    return {(r["category"], r["store"]): r["amount"] for r in result["totals"]}
