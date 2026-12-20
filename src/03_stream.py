"""Tapşırıq 3: sətir-sətir oxuma, pis sətirlərin sayılması, tracemalloc.

İstifadə: python src/03_stream.py <ID>
"""
import json
import sys

from agg import aggregate_generator
from config import out_path


def main(sid: int) -> None:
    result = aggregate_generator(sid)
    out = out_path("agg_generator.json")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    summary = {k: result[k] for k in (
        "rows", "groups", "bad_raw", "fixed", "invalid",
        "fixed_sum", "grand_total", "fixed_impact_pct", "seconds", "peak_mb"
    )}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"→ {out}")


if __name__ == "__main__":
    main(int(sys.argv[1]))
