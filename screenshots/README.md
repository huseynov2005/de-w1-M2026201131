# Ekran görüntüləri

Hər şəkildə **terminal**, `whoami`, `date` və **ID (`M2026201131` / `2026201131`)**
aydın görünməlidir. Data faylları repo-ya yüklənmir; şəkillərdə yalnız ölçmə nəticələri görünsün.

| Fayl | Vəziyyət | Terminal əmrləri |
| --- | --- | --- |
| `01_muhit.png` | ✓ var | `whoami` · `date` · `python --version` · `pip list \| head` |
| `02_data.png` | ✓ var | `whoami` · `date` · `python src/prepare_data.py 2026201131` |
| `03_generator.png` | ✓ var | `whoami` · `date` · `python src/03_stream.py 2026201131` |
| `04_formats.png` | əlavə edilməlidir | `whoami` · `date` · `python src/04_formats.py 2026201131` |
| `05_methods.png` | əlavə edilməlidir | `whoami` · `date` · `python src/05_methods.py 2026201131` |

PowerShell-də `head` ekvivalenti: `pip list | Select-Object -First 10`.
`04` və `05` şəkillərini çəkib repo-ya əlavə etmək lazımdır (tapşırıq: "hər ekran
görüntüsündə whoami, date və ID görünməlidir").
