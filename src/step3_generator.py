import csv
import time
import tracemalloc
from collections import defaultdict

PATH = "sales_2026201131.csv"


def read_rows(path):
    """Generator: faylı sətir-sətir oxuyur, hamısını yaddaşa yükləmir."""
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)  # başlıq sətri
        for row in reader:
            yield row


def main():
    totals = defaultdict(float)   # (category, store) -> cəm
    rows = 0
    bad = 0            # float() ilə çevrilməyən sətirlər
    bad_sum = 0.0      # onların düzəldilmiş məbləğlərinin cəmi

    tracemalloc.start()
    t0 = time.perf_counter()

    for _id, category, store, amount, _sold_at in read_rows(PATH):
        rows += 1
        try:
            a = float(amount)
        except ValueError:
            bad += 1
            a = float(amount.replace(",", "."))   # "12,5" -> 12.5
            bad_sum += a
        totals[(category, store)] += a

    elapsed = time.perf_counter() - t0
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    grand = sum(totals.values())
    for key in sorted(totals):
        print(key, round(totals[key], 2))
    print("-" * 40)
    print("Sətir sayı:", rows)
    print("Çevrilməyən sətir:", bad)
    print("Onların məbləği:", round(bad_sum, 2),
          f"(ümumi cəmin {bad_sum / grand:.4%}-i)")
    print("Ümumi cəm:", round(grand, 2))
    print("Müddət (san):", round(elapsed, 2))
    print("Maks. yaddaş (MB):", round(peak / 1024 / 1024, 2))


if __name__ == "__main__":
    main()