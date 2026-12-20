# Ekran görüntüləri

Hər şəkildə **terminal**, `whoami`, `date` və **ID (`2026201131`)** aydın görünməlidir.
Data faylları repo-ya yüklənmir, şəkillərdə yalnız ölçmə nəticələri görünsün.

| Fayl | Terminalda işə salınan əmrlər |
| --- | --- |
| `01_env.png` | `whoami` · `date` · `python --version` · `pip list \| head` |
| `02_data.png` | `whoami` · `date` · `python src/prepare_data.py 2026201131` |
| `03_stream.png` | `whoami` · `date` · `python src/03_stream.py 2026201131` |
| `04_formats.png` | `whoami` · `date` · `python src/04_formats.py 2026201131` |
| `05_methods.png` | `whoami` · `date` · `python src/05_methods.py 2026201131` |

PowerShell üçün `head` ekvivalenti: `pip list | Select-Object -First 10`.
