# Həftə 1 — Mühit, formatlar və böyük fayllar

**Tələbə:** Rüstəm Hüseynov · **ID:** M2026201131 (generator üçün `2026201131`) · **Qrup:** M656a1

Bu repo Python ilə Data Mühəndisliyi fənni üzrə fərdi tapşırığın icrasıdır.
Bütün rəqəmlər `python gen_w1.py 2026201131` ilə yaradılmış öz data üzərində ölçülmüşdür.

## Quraşdırma

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

## İşə salma

```bash
python src/run_all.py 2026201131
```

Ayrı-ayrı addımlar:

| Əmr | Tapşırıq |
| --- | --- |
| `python src/prepare_data.py 2026201131` | Data yaratmaq, sətir sayı və ölçü |
| `python src/03_stream.py 2026201131` | Generatorla sətir-sətir aqreqasiya, `tracemalloc` |
| `python src/04_formats.py 2026201131` | JSON Lines / Parquet(snappy) / Parquet(zstd), 3 ölçmənin medianı |
| `python src/05_methods.py 2026201131` | Generator / pandas `chunksize` / DuckDB müqayisəsi |

Ölçmə nəticələri `data/` qovluğunda JSON olaraq yazılır. **Data faylları və ölçmə çıxışları repo-ya daxil edilmir** (`.gitignore`); hesabatdakı rəqəmlər məhz bu JSON-lardan götürülmüşdür.

## Fayl strukturu

```
gen_w1.py          — müəllimin generatoru (dəyişdirilməyib)
src/config.py      — ümumi yollar
src/prepare_data.py
src/agg.py         — ortaq oxuma / çevirmə / aqreqasiya
src/03_stream.py
src/04_formats.py
src/05_methods.py
src/run_all.py
screenshots/       — ekran görüntüləri və onların əmrləri
REPORT.md          — 1 səhifəlik hesabat
DECISIONS.md       — qərar jurnalı
AI_USAGE.md        — AI alətlərindən istifadə
```

## Müdafiə üçün

Kodda əsas yerlər: `parse_amount()` (vergülün onluq ayırıcı kimi emalı),
`aggregate_generator()` (sətir-sətir oxuma), `median_time()` (3 ölçmənin medianı),
`aggregate_pandas()` və `aggregate_duckdb()` (eyni nəticənin alternativ üsulları).
