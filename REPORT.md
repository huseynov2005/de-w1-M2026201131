# Hesabat — Həftə 1: Mühit, formatlar və böyük fayllar

**Rüstəm Hüseynov** · ID **M2026201131** (generator üçün `2026201131`) · Qrup **M656a1**
Data: `sales_2026201131.csv` — **1 156 389 sətir**, **46.875 MB**, 6 kateqoriya × 4 mağaza = **24 qrup**.
Bütün müddətlər bu kompüterdə 3 ölçmənin **medianıdır**.

## (a) Hansı format ən səmərəlidir?

| Format | Ölçü, MB | Yazma, s | Tam oxuma, s | Yalnız `amount`, s |
| --- | ---: | ---: | ---: | ---: |
| CSV (mənbə) | 46.875 | — | 0.8035 | 0.9165 |
| JSON Lines | 115.795 | 4.9665 | 2.3323 | 5.6447 |
| Parquet (snappy) | 9.067 | 1.1039 | **0.0959** | **0.0108** |
| **Parquet (zstd)** | **5.644** | 1.1417 | 0.1126 | 0.0130 |

Bu data üçün ən səmərəli format **Parquet (zstd)**: CSV-dən **8.3 dəfə**, JSON Lines-dan
**20.5 dəfə** kiçikdir; tam oxuma 0.1126 s, yalnız `amount` 0.0130 s.
Əgər məqsəd yalnız sürətdirsə, snappy tam oxumada 0.0959 s ilə bir qədər öndədir,
lakin 9.067 MB yer tutur. JSON Lines 115.795 MB olmaqla CSV-dən də böyükdür: hər sətirdə
açar adları (`"id"`, `"category"`, `"store"`, `"amount"`, `"sold_at"`) təkrarlanır,
Parquet isə sxemanı bir dəfə saxlayıb sütunları sıxışdırır.

Parquet metadata: **2 row group**, `ZSTD`, `amount` fiziki tipi `DOUBLE`, min **0.21**,
max **3120.92**, null yoxdur — bu statistika sütun səviyyəsində oxumanı atlamağa imkan verir.

Üç aqreqasiya üsulu da **eyni 24 qrup** verdi; maksimal fərq **0.00**:

| Üsul | Müddət, s | `tracemalloc` piki, MB |
| --- | ---: | ---: |
| Generator (`csv.reader`) | 9.446 | 0.070 |
| pandas (`chunksize=100 000`) | 1.452 | 49.23 |
| DuckDB (`read_csv_auto` + SQL) | 0.115 | 0.004* |

\* DuckDB-nin native yaddaşı `tracemalloc` tərəfindən görünmür; rəqəm yalnız Python tərəfini əks etdirir.

## (b) `store` sütununda vergül

Generator `csv.writer` ilə `Bakı, Nərimanov` dəyərini yazarkən onu **iki dırnaq içində**
saxlayır: `1,avto,"Bakı, Nərimanov",67.07,2026-05-23`. `csv.reader`, pandas və DuckDB
bu sahəni **bir sütun** kimi oxuyurlar; ona görə sütunlar sürüşmür və nəticə 24 qrupdur
(vergülütərəf nəzərə alınsaydı 28 qrup olardı). `split(",")` ilə əl ilə bölmək isə
sütunları sürüşdürərdi.

## (c) Ədədə çevrilməyən sətirlər

`float("67,07")` xəta verir. Generatorun 14-cü sətrində `amount`-un 0.3% ehtimalla
nöqtəsi vergüllə əvəz olunur: **3 475 sətir** (sətirlərin **0.30%**-ı). Hamısında onluq
ayırıcı vergül idi; `replace(",", ".")` ilə **3 475-i də düzəldim**, qalan **0** sətir
etibarsız oldu. Bu sətirlərin cəmi **116 789.88** olub, ümumi **38 333 453.43**-ün
**0.3047%**-ini təşkil edir; ən çox təsir `kitab × Şəki` qrupunda **0.3671%** oldu
(24 qrupun hamısında az da olsa düzəliş var). Düzəliş edilməsəydi, hər qrupun məbləği
azalardı; düzəldikdən sonra üç üsulun nəticəsi birebir üst-üstə düşdü.

**Öyrəndiklərim:** `wc -l`/`du` ekvivalenti ilə 1 156 389 sətiri Excel-ə açmadan saydım;
Parquet metadata və `DESCRIBE` göstərdi ki, CSV-də `amount` qarışıq tip (`VARCHAR`) olduğu
üçün bütün sütun oxunub təmizlənməlidir, Parquet-də isə tip və min/max statistikası artıq
yaddaşdadır.
