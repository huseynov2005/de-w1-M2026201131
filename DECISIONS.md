# Qərar jurnalı

Bütün qərarlar `sales_2026201131.csv` (**1 156 389 sətir, 46.875 MB**) üzərindəki
ölçmələrə əsaslanır.

## 1. 3-cü tapşırıq: `csv.reader` ilə sətir-sətir oxuma

**Seçdim:** generator funksiyası (`src/agg.py`), `tracemalloc` ilə yaddaş piki **0.070 MB**,
müddət **9.446 s**.
**Rədd etdim:** bütün 46.875 MB faylı bir dəfəyə `pd.read_csv` ilə oxumaq.
**Səbəb:** eyni aqreqasiya `chunksize=100 000` ilə **1.452 s** işləyir, amma yaddaş piki
**49.23 MB**-dır — 1 156 389 sətir üçün sətir-sətir üsul yaddaşda **~700 dəfə** az yer
tutur. Tapşırığın məqsədi böyük fayllarla iş olduğundan ölçümləyə bu üsulu əsas götürdüm;
pandas variantını 5-ci tapşırıqda ayrıca müqayisə üçün yazdım.

## 2. Vergüllü ədədlər: düzəlt, atma

**Seçdim:** `amount` dəyərindəki `,` ni `.` ilə əvəz edib `float`-a çevirmək.
**Rədd etdim:** bu sətirləri `except` ilə Skip etmək.
**Səbəb:** generator 3 475 sətirdə (0.30%) onluq ayırıcını vergülə dəyişir. Onları
atsaydım, ümumi **38 333 453.43** məbləğ **116 789.88** (0.3047%) azalardı; ən böyük
qrup sapması `kitab × Şəki` üçün **0.3671%** olardı. Hamısı düzgün ədəd olduğu üçün
düzəliş etmək itkisiz həll oldu; etibarsız sətir sayı **0** qaldı.

## 3. Saxlama formatı: Parquet (zstd)

**Seçdim:** `Parquet (zstd)` — **5.644 MB**, yazma **1.1417 s**, tam oxuma **0.1126 s**,
yalnız `amount` **0.0130 s**.
**Rədd etdim:** JSON Lines (**115.795 MB**, yazma **4.9665 s**, oxuma **2.3323 s**) və
CSV-ni əsas format kimi saxlamaq (**46.875 MB**, oxuma **0.8035 s**).
**Səbəb:** JSON Lines açar adlarını hər sətirdə təkrarlayır, CSV isə tipləri saxlamır
(`DESCRIBE` görə `amount = VARCHAR`). Zstd faylı CSV-dən 8.3 dəfə kiçikdir; metadata
2 row group və `amount` üçün min **0.21** / max **3120.92** statistika saxlayır.
Snappy bir qədər tez oxunur (0.0959 s), lakin 9.067 MB olduğu üçün arxiv üçün zstd seçdim.

## 4. `store` sütununun oxunması

**Seçdim:** `csv` modulunun dırnaqlı sahələri tanımasına (`csv.reader`, pandas, DuckDB)
güvənmək.
**Rədd etdim:** `line.split(",")` ilə əl ilə ayırma.
**Səbəb:** `Bakı, Nərimanov` dəyəri CSV-də `"Bakı, Nərimanov"` kimi yazılır. Əl ilə
bölsəydim 5 əvəzinə 6 sütun alardım və aqreqasiya **24** əvəzinə **28** qrup verərdi.

## 5. Üç üsulun yoxlanması

**Seçdim:** DuckDB SQL (`read_csv_auto` + `GROUP BY`) ilə müstəqil yoxlama.
**Rədd etdim:** pandas nəticəsini "doğru" qəbul edib generator nəticəsini yenidən
pandas ilə hesablamaq.
**Səbəb:** üç müstəqil icraçı (**0.070 / 49.23 / 0.004 MB** pik; **9.446 / 1.452 /
0.115 s**) eyni 24 qrup və **max_abs_diff = 0.00** verdi. Beləliklə, vergül düzəlişi və
dırnaqlı `store` oxuması üç üsulda da eyni işləyir.
