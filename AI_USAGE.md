# AI istifadəsi

AI aləti (CodeMode / AI köməkçisi) aşağıdakı yerlərdə istifadə edilmişdir:

1. **Kod iskeletinin və boru hattının tərtibatı** — `src/` daxilindəki skriptlərin
   yazılması, `parse_amount()`, aqreqasiya funksiyaları və ölçmə dövrələri.
2. **Benchmark quruluşu** — hər format üçün 3 ölçmənin medianının hesablanması,
   `tracemalloc` ilə yaddaş piki, üç üsulun nəticələrinin avtomatik müqayisəsi.
3. **Sənədləşdirmə** — `README.md`, `REPORT.md` və `DECISIONS.md` ifadələrinin
   redaktəsi.

**Vacib qeyd:** hesabatdakı bütün rəqəmlər bu kompüterdə
`python src/run_all.py 2026201131` əmri ilə real ölçmələrdən alınmışdır; AI tərəfindən
"uydurulmuş" rəqəm yoxdur. Data faylı müəllimin `gen_w1.py` generatoru ilə mənim
ID-m (`2026201131`) üçün yaradılmışdır.

Kodun əsas qərarlarını (vergüllü ədədlərin emalı, `csv` modulunun vergüllü `store`
dəyərlərini düzgün oxuması, üç aqreqasiya üsulunun eyni nəticə verməsi) müdafiədə
şifahi olaraq izah edə bilərəm.
