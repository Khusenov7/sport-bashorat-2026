# 🏟️ Sport infratuzilmasini tahlil qilish va ehtiyojni bashorat qilish tizimi

**GitHub repository:** [Khusenov7/sport-bashorat-2026](https://github.com/Khusenov7/sport-bashorat-2026)

## 1. Loyiha haqida

Ushbu loyiha O‘zbekiston hududlaridagi sport infratuzilmasi holatini tahlil qilish, sport tashkilotlari va sport inshootlari o‘rtasidagi nisbatni baholash hamda hududlarning sport inshootlariga bo‘lgan nisbiy ehtiyojini aniqlash uchun ishlab chiqilgan.

Tizim PostgreSQL ma’lumotlar bazasidan hududiy statistik ma’lumotlarni oladi, Python yordamida ehtiyoj indekslarini hisoblaydi, natijalarni qayta PostgreSQL bazasiga yozadi va Apache Superset orqali vizual ko‘rinishda taqdim etadi.

Loyihada Docker va Windows Task Scheduler yordamida bashorat jarayonini avtomatlashtirish ham yo‘lga qo‘yilgan.

### Loyihaning asosiy maqsadlari

- O‘zbekiston hududlari bo‘yicha sport infratuzilmasini tahlil qilish.
- Sport tashkilotlari va sport inshootlari o‘rtasidagi nisbatni aniqlash.
- Hududlarning ehtiyoj indeksini 0–100 oralig‘ida hisoblash.
- Hududlarni ehtiyoj darajasi bo‘yicha tasniflash.
- Natijalarni PostgreSQL bazasida saqlash.
- Bashorat jarayonini Docker orqali bajarish.
- Bashoratni belgilangan vaqtda avtomatik ishga tushirish.
- Natijalarni Apache Superset dashboard orqali ko‘rsatish.
- Hududiy ehtiyojni interaktiv xaritada tasvirlash.

## 2. Ishlatilgan texnologiyalar

| Texnologiya | Vazifasi |
|---|---|
| Python 3.13 | Ma’lumotlarni qayta ishlash va hisoblash |
| Pandas | Jadval ma’lumotlarini tahlil qilish |
| NumPy | Sonli hisoblashlar |
| Scikit-learn | Mashinaviy o‘rganish kutubxonasi |
| SQLAlchemy | PostgreSQL bilan ishlash |
| Psycopg2 | PostgreSQL drayveri |
| Python-dotenv | Muhit o‘zgaruvchilarini yuklash |
| PostgreSQL | Ma’lumotlarni saqlash |
| Docker | Dasturni konteynerda ishga tushirish |
| Apache Superset | Dashboard va vizual tahlil |
| Folium | Interaktiv xarita yaratish |
| Shapely | Geometrik obyektlarni qayta ishlash |
| GeoJSON | Hududlar geometriyasini saqlash |
| Git va GitHub | Kodlarni versiyalash va saqlash |
| PowerShell | Avtomatlashtirish va boshqaruv |
| Windows Task Scheduler | Bashoratni rejalashtirilgan vaqtda ishga tushirish |

## 3. Tizim arxitekturasi

Tizim quyidagi ketma-ketlikda ishlaydi:

```text
                 GITHUB
                    |
                    v
             DOCKER BUILD
                    |
                    v
             DOCKER IMAGE
                    |
                    v
          DOCKER CONTAINER
                    |
                    v
          PYTHON BASHORAT MODELI
                    |
                    v
              POSTGRESQL
                    |
          +---------+---------+
          |                   |
          v                   v
    APACHE SUPERSET      FOLIUM XARITA
          |                   |
          v                   v
     DASHBOARD          INTERAKTIV HTML
```

Avtomatlashtirish jarayoni:

```text
Windows Task Scheduler
          |
          v
bashoratni_ishga_tushirish.ps1
          |
          v
docker run
          |
          v
ehtiyoj_saqlash.py
          |
          v
PostgreSQL jadvalini yangilash
          |
          v
Superset dashboard
```

## 4. Loyiha fayllari va ularning vazifalari

### 4.1. Asosiy Python fayllari

| Fayl | Vazifasi |
|---|---|
| `database.py` | PostgreSQL bazasiga ulanish, ulanishni tekshirish va hududiy statistik ma’lumotlarni olish. |
| `ehtiyoj_model.py` | Hududlarning sport inshootlariga bo‘lgan ehtiyoj indeksini hisoblash, toifalarga ajratish va reyting shakllantirish. |
| `ehtiyoj_saqlash.py` | Hisoblangan ehtiyoj natijalarini `sport_ehtiyoj_bashorati` jadvaliga saqlash. |
| `model.py` | Sport infratuzilmasini bir nechta ko‘rsatkich asosida ustuvorlik bo‘yicha baholash. |
| `saqlash.py` | `model.py` orqali olingan ustuvorlik natijalarini `bashorat_natijalari` jadvaliga yozish. |
| `hududlarni_solish.py` | GeoJSON faylidagi hudud nomlarini PostgreSQL ma’lumotlari bilan taqqoslash. |
| `markaziy_nuqtalar.py` | GeoJSON poligonlari asosida hududlarning vakillik markaziy nuqtalarini aniqlash. |
| `xarita_tayyorlash.py` | Ehtiyoj natijalarini GeoJSON geometriyalari bilan birlashtirish va xarita ma’lumotlarini PostgreSQL bazasiga yozish. |
| `xarita_rangli.py` | PostgreSQL ma’lumotlari asosida Folium interaktiv xaritasini yaratish. |
| `main.py` | Asosiy ishga tushirish fayli uchun ajratilgan joy. Hozircha faol funksional kod mavjud emas. |

### 4.2. Docker va avtomatlashtirish fayllari

| Fayl | Vazifasi |
|---|---|
| `Dockerfile` | Python muhitini yaratish, kutubxonalarni o‘rnatish, kodlarni konteynerga nusxalash va asosiy dasturni ishga tushirish. |
| `bashoratni_ishga_tushirish.ps1` | Docker konteynerida bashoratni bajarish, natijalarni log faylga yozish va xatolarni qayd etish. |
| `start_xarita_server.ps1` | 8091-portda xarita HTML faylini taqdim etuvchi lokal HTTP serverni ishga tushirish. |
| `requirements.txt` | Python loyihasining asosiy kutubxonalari ro‘yxati. |
| `.gitignore` | Maxfiy fayllar, virtual muhit va zaxira fayllarni GitHub’ga yuborishdan himoya qilish. |
| `.dockerignore` | Keraksiz va maxfiy fayllarni Docker image yaratish jarayoniga kiritmaslik. |

### 4.3. Geografik va boshqa fayllar

| Fayl | Vazifasi |
|---|---|
| `uzbekistan_regional.geojson` | O‘zbekistonning 14 ta hududi bo‘yicha geografik chegaralar va geometriya ma’lumotlari. |
| `sport_ehtiyoj_qizil_yashil.html` | Folium orqali yaratiladigan interaktiv xarita. Ishlash vaqtida hosil qilinadi. |
| `logs/bashorat.log` | Avtomatik bashorat jarayonining bajarilish natijalari va xatoliklari qayd etiladigan log fayli. |
| `.env` | Lokal PostgreSQL ulanish sozlamalari. GitHub’ga joylanmaydi. |
| `.env.docker` | Docker konteyneridan PostgreSQL’ga ulanish sozlamalari. GitHub’ga joylanmaydi. |
| `venv/` | Lokal Python virtual muhiti. |
| `README.md` | Loyiha hujjatlari va ishga tushirish qo‘llanmasi. |

**Muhim:** `.env`, `.env.docker`, `venv/`, SQL zaxiralari va boshqa maxfiy yoki katta hajmli fayllar GitHub repository’ga yuborilmaydi.

## 5. Bashorat modelining ishlash prinsipi

### 5.1. Ma’lumotlarni olish

`database.py` fayli PostgreSQL bazasiga SQLAlchemy orqali ulanadi.

Boshlang‘ich ma’lumotlar quyidagi VIEW orqali olinadi:

```sql
public.hududiy_sport_statistikasi
```

Ushbu VIEW hududlar bo‘yicha sport inshootlari va sport tashkilotlari sonini taqdim etadi.

### 5.2. Ehtiyoj bosimini hisoblash

Asosiy ehtiyoj modeli sport tashkilotlari sonining sport inshootlari soniga nisbatidan foydalanadi:

```python
ehtiyoj_bosimi = tashkilotlar_soni / inshootlar_soni
```

Sport inshootlari soni nol bo‘lgan holatda nolga bo‘lishning oldini olish uchun qiymat alohida qayta ishlanadi.

### 5.3. Normallashtirish

Ko‘rsatkichlar 0–100 oralig‘iga o‘tkaziladi:

```text
Indeks = (X - Xmin) / (Xmax - Xmin) * 100
```

Bu yerda:

- X — hududning ehtiyoj bosimi;
- Xmin — eng kichik ko‘rsatkich;
- Xmax — eng katta ko‘rsatkich.

Agar barcha hududlarda ko‘rsatkich bir xil bo‘lsa, natija 0 sifatida belgilanadi.

### 5.4. Ehtiyoj darajasini aniqlash

Hisoblangan indeks quyidagi mezonlar bo‘yicha tasniflanadi:

| Ehtiyoj indeksi | Daraja |
|---|---|
| 67–100 | Yuqori ehtiyoj |
| 34–66.99 | O‘rta ehtiyoj |
| 0–33.99 | Past ehtiyoj |

Natijalar ehtiyoj indeksi kamayish tartibida saralanadi va hududlar reytingi shakllantiriladi.

**Izoh:** Ushbu indeks mavjud statistik ma’lumotlar asosida hududlarning nisbiy ehtiyojini baholaydi. U kelajakdagi talabni vaqt qatorlari asosida prognoz qilish bilan bir xil emas.

### 5.5. Natijalarni PostgreSQL’ga yozish

`ehtiyoj_saqlash.py` hisoblangan natijalarni quyidagi jadvalga yozadi:

```sql
public.sport_ehtiyoj_bashorati
```

Jadvalning asosiy ustunlari:

| Ustun | Tavsifi |
|---|---|
| `reyting` | Hududning reytingdagi o‘rni |
| `hudud` | Hudud nomi |
| `ehtiyoj_indeksi` | Hisoblangan ehtiyoj indeksi |
| `ehtiyoj_darajasi` | Yuqori, o‘rta yoki past ehtiyoj |

Jadval `if_exists="replace"` parametri bilan qayta yaratiladi. Shu sababli har bir ishga tushirishda avvalgi jadval o‘rniga yangi natijalar yoziladi.

**Eslatma:** Jadval qayta yaratilgani sababli Superset’da ruxsatlar yoki dataset ustunlari bilan bog‘liq muammolar yuzaga kelsa, ularni qayta tekshirish talab qilinishi mumkin.

## 6. Kerakli dasturlar

Loyihani ishga tushirish uchun quyidagilar talab qilinadi:

1. Windows 10 yoki Windows 11.
2. Python 3.13 yoki mos versiya.
3. Git.
4. Docker Desktop.
5. PostgreSQL.
6. Apache Superset.
7. Windows PowerShell.

Loyihaning joriy ishchi muhitida:

- Python: 3.13.3
- Docker: Docker Desktop
- PostgreSQL: 16
- Superset: 6.1.0
- PostgreSQL porti: 5433 (Windows host)
- PostgreSQL porti: 5432 (Docker tarmog‘i)
- Superset porti: 8089
- Xarita serveri: 8091

## 7. Loyihani GitHub’dan yuklab olish

PowerShell oynasini oching.

### 1-qadam. Repository’ni klonlash

```powershell
cd D:\
git clone https://github.com/Khusenov7/sport-bashorat-2026.git
```

Bu buyruq GitHub’dagi loyihani kompyuterga yuklab oladi.

### 2-qadam. Loyiha papkasiga kirish

```powershell
cd "D:\sport-bashorat-2026"
```

Agar loyiha boshqa papkaga yuklangan bo‘lsa, uning haqiqiy manzilidan foydalaning.

### 3-qadam. Fayllarni tekshirish

```powershell
Get-ChildItem
```

Repository tarkibidagi fayllar ro‘yxatini chiqaradi.

## 8. Python virtual muhitini sozlash

### 1-qadam. Virtual muhit yaratish

```powershell
python -m venv venv
```

Bu buyruq loyiha uchun alohida Python muhiti yaratadi.

### 2-qadam. Virtual muhitni faollashtirish

```powershell
.\venv\Scripts\Activate.ps1
```

Agar PowerShell skript bajarishga ruxsat bermasa:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

So‘ng virtual muhitni qayta faollashtiring:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3-qadam. Pip yangilash

```powershell
python -m pip install --upgrade pip
```

### 4-qadam. Kerakli kutubxonalarni o‘rnatish

```powershell
pip install -r requirements.txt
```

`requirements.txt` tarkibidagi asosiy kutubxonalar:

```text
pandas
numpy
scikit-learn
sqlalchemy
psycopg2-binary
python-dotenv
```

Xarita modullarini lokal muhitda ishlatish uchun qo‘shimcha kutubxonalar:

```powershell
pip install folium shapely
```

## 9. PostgreSQL ulanishini sozlash

Loyiha PostgreSQL bilan ishlashi uchun `.env` fayli kerak.

### 9.1. Lokal muhit uchun `.env`

Loyiha asosiy papkasida `.env` faylini yarating:

```env
DB_HOST=localhost
DB_PORT=5433
DB_NAME=sports_analytics
DB_USER=YOUR_DATABASE_USER
DB_PASSWORD=YOUR_DATABASE_PASSWORD
```

`YOUR_DATABASE_USER` va `YOUR_DATABASE_PASSWORD` o‘rniga o‘zingizning PostgreSQL foydalanuvchi nomingiz va parolingizni kiriting.

### 9.2. Docker muhiti uchun `.env.docker`

Docker konteyneri PostgreSQL’ga Docker tarmog‘i orqali ulanadi.

`.env.docker` fayli:

```env
DB_HOST=superset_db
DB_PORT=5432
DB_NAME=sports_analytics
DB_USER=YOUR_DATABASE_USER
DB_PASSWORD=YOUR_DATABASE_PASSWORD
```

**Muhim farq:**

- Lokal Python dasturi uchun `localhost:5433`.
- Docker konteyneri uchun `superset_db:5432`.

`superset_db` — Docker tarmog‘idagi PostgreSQL konteynerining nomi.

`.env` va `.env.docker` fayllarini hech qachon GitHub’ga joylamang.

## 10. PostgreSQL bilan ulanishni tekshirish

Avval PostgreSQL konteyneri ishlayotganini tekshiring:

```powershell
docker ps
```

PostgreSQL konteyneri mavjudligini tekshirish:

```powershell
docker ps --filter "name=superset_db"
```

Docker tarmog‘ini tekshirish:

```powershell
docker network ls
```

Lokal Python muhitida ulanishni tekshirish:

```powershell
python -c "from database import ulanishni_tekshirish; exit(0 if ulanishni_tekshirish() else 1)"
```

Kutiladigan natija:

```text
PostgreSQL bilan ulanish muvaffaqiyatli!
VIEW dagi hududlar soni: 14
```

## 11. Dasturni lokal muhitda ishga tushirish

### 11.1. PostgreSQL ma’lumotlarini ko‘rish

```powershell
python database.py
```

Ushbu buyruq hududiy sport statistikasi ma’lumotlarini chiqaradi.

### 11.2. Ehtiyoj modelini bajarish

```powershell
python ehtiyoj_model.py
```

Hududlarning ehtiyoj indekslarini hisoblaydi va reytingni chiqaradi.

### 11.3. Natijalarni bazaga saqlash

```powershell
python ehtiyoj_saqlash.py
```

Natijalarni `public.sport_ehtiyoj_bashorati` jadvaliga yozadi.

### 11.4. Muqobil ustuvorlik modelini ishga tushirish

```powershell
python model.py
```

Bu modul hududlarni uchta ko‘rsatkich asosida ustuvorlik bo‘yicha baholaydi.

```powershell
python saqlash.py
```

Natijalarni `public.bashorat_natijalari` jadvaliga yozadi.

Ushbu modul Docker orqali har kuni ishlaydigan asosiy ehtiyoj modelidan alohida hisoblanadi.

## 12. Docker orqali loyihani ishga tushirish

Docker loyihani alohida konteynerda bajarish imkonini beradi.

### 12.1. Docker ishlayotganini tekshirish

```powershell
docker version
```

### 12.2. GitHub’dan Docker image yaratish

```powershell
docker build -t sport-bashorat:latest "https://github.com/Khusenov7/sport-bashorat-2026.git#main"
```

Ushbu buyruq:

1. GitHub repository’ga murojaat qiladi.
2. `main` branch kodlarini build kontekstiga oladi.
3. `Dockerfile` asosida Python muhitini yaratadi.
4. `requirements.txt` kutubxonalarini o‘rnatadi.
5. Loyiha kodlarini konteyner image ichiga nusxalaydi.
6. `sport-bashorat:latest` nomli image yaratadi.

**Izoh:** Bu jarayon tayyor image’ni Docker Hub’dan yuklab olish emas. Image GitHub’dagi source kod asosida lokal kompyuterda yaratiladi.

### 12.3. Docker image mavjudligini tekshirish

```powershell
docker images
```

Yoki:

```powershell
docker image inspect sport-bashorat:latest
```

### 12.4. Docker orqali PostgreSQL ulanishini tekshirish

```powershell
docker run --rm --network superset_default --env-file .env.docker sport-bashorat:latest python -c "from database import ulanishni_tekshirish; exit(0 if ulanishni_tekshirish() else 1)"
```

Bu buyruq bashoratni ishga tushirmaydi. Faqat konteyner ichidan PostgreSQL bilan aloqa mavjudligini tekshiradi.

### 12.5. Docker orqali bashoratni bajarish

```powershell
docker run --rm --network superset_default --env-file .env.docker sport-bashorat:latest
```

Bu buyruq Dockerfile ichidagi quyidagi buyruqni bajaradi:

```dockerfile
CMD ["python", "ehtiyoj_saqlash.py"]
```

Natijada:

- PostgreSQL’dan hududiy ma’lumotlar olinadi.
- Ehtiyoj indekslari hisoblanadi.
- 14 ta hudud reytingi shakllantiriladi.
- Natijalar PostgreSQL bazasiga saqlanadi.

`--rm` parametri ish tugagach vaqtinchalik konteynerni o‘chiradi. Docker image esa saqlanib qoladi.

### 12.6. PostgreSQL’da natijalarni tekshirish

```powershell
docker exec superset_db psql -U superset -d sports_analytics -c "SELECT COUNT(*) AS hududlar_soni FROM public.sport_ehtiyoj_bashorati;"
```

Kutiladigan natija:

```text
 hududlar_soni
---------------
            14
```

Batafsil natijalar:

```powershell
docker exec superset_db psql -U superset -d sports_analytics -c "SELECT reyting, hudud, ehtiyoj_indeksi, ehtiyoj_darajasi FROM public.sport_ehtiyoj_bashorati ORDER BY reyting;"
```

## 13. Xarita ma’lumotlarini tayyorlash

Loyihada hududlarning geografik chegaralari GeoJSON faylidan olinadi.

### 13.1. GeoJSON va PostgreSQL hududlarini taqqoslash

```powershell
python hududlarni_solish.py
```

GeoJSON va PostgreSQL hudud nomlarini solishtiradi.

### 13.2. Hududlarning markaziy nuqtalarini aniqlash

```powershell
python markaziy_nuqtalar.py
```

Shapely yordamida hudud poligonlarining vakillik markaziy nuqtalarini aniqlaydi.

### 13.3. Xarita uchun ma’lumotlarni tayyorlash

```powershell
python xarita_tayyorlash.py
```

Ushbu dastur:

1. Bashorat natijalarini PostgreSQL’dan oladi.
2. Hudud nomlarini standartlashtiradi.
3. GeoJSON geometriyalarini o‘qiydi.
4. Har bir hududga ehtiyoj indeksini biriktiradi.
5. Hududlarni ehtiyoj darajasiga qarab ranglaydi.
6. 14 ta poligon va 14 ta markaziy nuqta shakllantiradi.
7. Natijalarni `public.sport_ehtiyoj_xarita` jadvaliga yozadi.

Jami 28 ta geografik obyekt hosil qilinadi.

### 13.4. Folium xaritasini yaratish

```powershell
python xarita_rangli.py
```

Natijada quyidagi HTML fayl yaratiladi:

```text
sport_ehtiyoj_qizil_yashil.html
```

Xaritada:

- Qizil rang — yuqori ehtiyoj.
- Yashil rang — past ehtiyoj.
- Hudud ustiga sichqoncha olib borilganda uning nomi va ehtiyoj indeksi ko‘rsatiladi.

### 13.5. Xarita serverini ishga tushirish

```powershell
.\start_xarita_server.ps1
```

Ushbu skript 8091-portda lokal HTTP serverni ishga tushiradi.

Xaritani brauzerda ochish:

```text
http://localhost:8091/sport_ehtiyoj_qizil_yashil.html
```

## 14. Bashoratni avtomatlashtirish

Loyihada bashorat jarayoni Windows Task Scheduler orqali avtomatlashtirilgan.

### 14.1. Avtomatlashtirish skripti

`bashoratni_ishga_tushirish.ps1` fayli quyidagi ishlarni bajaradi:

1. Loyiha papkasiga o‘tadi.
2. `logs` papkasini yaratadi.
3. `.env.docker` fayli mavjudligini tekshiradi.
4. Docker konteynerini ishga tushiradi.
5. Bashorat natijalarini log fayliga yozadi.
6. Xatolik yuz bersa, uni qayd etadi.
7. Muvaffaqiyatli bajarilsa, `MUVAFFAQIYATLI` yozuvini chiqaradi.

### 14.2. Skriptni qo‘lda ishga tushirish

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File ".\bashoratni_ishga_tushirish.ps1"
```

### 14.3. Log faylini ko‘rish

```powershell
Get-Content ".\logs\bashorat.log" -Tail 25
```

Muvaffaqiyatli bajarilganda:

```text
MUVAFFAQIYATLI: Bashorat natijalari bazaga saqlandi.
```

### 14.4. Windows Task Scheduler’da vazifa yaratish

Vazifa nomi:

```text
SportEhtiyojBashorati
```

Quyidagi PowerShell buyruqlari orqali avtomatik vazifa yaratiladi:

```powershell
$taskName = "SportEhtiyojBashorati"

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument '-NoProfile -ExecutionPolicy Bypass -File "D:\shokh_005\Data Analysis\sport_bashorat\bashoratni_ishga_tushirish.ps1"' `
    -WorkingDirectory "D:\shokh_005\Data Analysis\sport_bashorat"

$trigger = New-ScheduledTaskTrigger -Daily -At "6:00AM"

$principal = New-ScheduledTaskPrincipal `
    -UserId "$env:USERDOMAIN\$env:USERNAME" `
    -LogonType Interactive `
    -RunLevel Limited

$settings = New-ScheduledTaskSettingsSet `
    -StartWhenAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 30) `
    -MultipleInstances IgnoreNew

Register-ScheduledTask `
    -TaskName $taskName `
    -Action $action `
    -Trigger $trigger `
    -Principal $principal `
    -Settings $settings `
    -Description "Sport ehtiyojini bashorat qilish va PostgreSQL bazasini yangilash" `
    -Force
```

Ushbu vazifa har kuni soat 06:00 da bashoratni ishga tushiradi.

**Muhim:** Ushbu konfiguratsiyada vazifa foydalanuvchi Windows tizimiga kirgan holatda bajariladi. Docker Desktop ishlayotgan bo‘lishi va PostgreSQL konteyneri mavjud bo‘lishi kerak. Kompyuter o‘chiq bo‘lsa, bashorat aynan belgilangan vaqtda bajarilmaydi.

### 14.5. Vazifani qo‘lda sinash

```powershell
Start-ScheduledTask -TaskName "SportEhtiyojBashorati"
```

10 soniya kutish:

```powershell
Start-Sleep -Seconds 10
```

Vazifa holatini tekshirish:

```powershell
Get-ScheduledTaskInfo -TaskName "SportEhtiyojBashorati" |
Format-List LastRunTime,LastTaskResult,NextRunTime
```

`LastTaskResult = 0` — vazifa muvaffaqiyatli bajarilganini bildiradi.

### 14.6. Vazifani o‘chirish

```powershell
Unregister-ScheduledTask -TaskName "SportEhtiyojBashorati" -Confirm:$false
```

### 14.7. Vazifani vaqtincha to‘xtatish

```powershell
Disable-ScheduledTask -TaskName "SportEhtiyojBashorati"
```

Qayta faollashtirish:

```powershell
Enable-ScheduledTask -TaskName "SportEhtiyojBashorati"
```

### 14.8.  Task Scheduler oynasidan skrinshotlar

**1. Avtomatlashtirilgan vazifalar ro‘yxati:**
SportEhtiyojBashorati vazifasining Task Scheduler kutubxonasida mavjudligi va holati.

![Task Scheduler vazifalar ro‘yxati](screenshots/01_task_scheduler.jpg)

**2. Vazifa sozlamalari:**
Vazifaning umumiy xususiyatlari va konfiguratsiyasi.

![Vazifa sozlamalari](screenshots/02_task_properties.jpg)

**3. Bashoratni ishga tushirish jadvali:**
Bashorat dasturining har kuni soat 06:00 da avtomatik ishga tushish jadvali.

![Ishga tushish jadvali](screenshots/03_task_trigger.jpg)

**4. Vazifaning bajarilish natijasi:**
Oxirgi ishga tushirish vaqti va bajarilish natijasi (0 yoki 0x0 — muvaffaqiyatli bajarilgan).

![Muvaffaqiyatli bajarilish](screenshots/04_task_result.jpg)

## 15. Apache Superset bilan integratsiya

Apache Superset PostgreSQL bazasiga ulanadi va bashorat natijalarini vizual ko‘rinishda taqdim etadi.

Superset manzili:

```text
http://localhost:8089
```

### 15.1. Ma’lumotlar bazasi

Superset orqali quyidagi ma’lumotlar bazasidan foydalaniladi:

```text
Database: sports_analytics
Host: superset_db
Port: 5432
```

### 15.2. Asosiy dataset

```sql
public.sport_ehtiyoj_bashorati
```

### 15.3. Dashboard uchun SQL so‘rovi

```sql
SELECT
    reyting,
    hudud,
    ehtiyoj_indeksi,
    ehtiyoj_darajasi
FROM public.sport_ehtiyoj_bashorati
ORDER BY reyting;
```

### 15.4. Dashboard’da aks ettiriladigan ko‘rsatkichlar

- Hududlar bo‘yicha ehtiyoj indekslari.
- Hududlarning reytingi.
- Yuqori ehtiyojli hududlar.
- Past ehtiyojli hududlar.
- Sport infratuzilmasi ehtiyojining geografik taqsimoti.
- O‘zbekiston hududlarining interaktiv xaritasi.

Bashorat jadvali qayta yaratilganidan keyin Superset dataset ustunlarini yangilash talab qilinishi mumkin.

## 16. Loyihani GitHub bilan sinxronlashtirish

O‘zgarishlarni GitHub’ga yuborish:

```powershell
git status
```

O‘zgarishlarni tekshirish.

```powershell
git add .
```

Fayllarni Git kuzatuviga qo‘shish.

```powershell
git commit -m "Update project documentation"
```

O‘zgarishlarni commit qilish.

```powershell
git push origin main
```

GitHub repository’ga yuborish.

Repository manzili:

https://github.com/Khusenov7/sport-bashorat-2026

## 17. Tezkor ishga tushirish buyruqlari

Loyiha oldindan sozlangan va PostgreSQL hamda Superset Docker konteynerlari ishlayotgan holatda bashoratni qayta bajarish uchun:

```powershell
cd "D:\shokh_005\Data Analysis\sport_bashorat"

docker run --rm --network superset_default --env-file .env.docker sport-bashorat:latest
```

Natijalarni tekshirish:

```powershell
docker exec superset_db psql -U superset -d sports_analytics -c "SELECT COUNT(*) FROM public.sport_ehtiyoj_bashorati;"
```

Logni tekshirish:

```powershell
Get-Content ".\logs\bashorat.log" -Tail 25
```

Dashboard:

```text
http://localhost:8089
```

Interaktiv xarita:

```text
http://localhost:8091/sport_ehtiyoj_qizil_yashil.html
```

## 18. Muammolarni bartaraf etish

### 18.1. PostgreSQL bilan ulanish xatosi

Tekshirish:

```powershell
docker ps
```

PostgreSQL konteyneri ishlayotganini tekshiring.

Docker tarmog‘ini tekshiring:

```powershell
docker network inspect superset_default
```

`.env.docker` faylida quyidagi qiymatlar to‘g‘ri ekanligini tekshiring:

```env
DB_HOST=superset_db
DB_PORT=5432
DB_NAME=sports_analytics
```

### 18.2. Docker image topilmasa

```powershell
docker images
```

Image mavjud bo‘lmasa, qayta build qiling:

```powershell
docker build -t sport-bashorat:latest "https://github.com/Khusenov7/sport-bashorat-2026.git#main"
```

### 18.3. Bashorat vazifasi bajarilmasa

```powershell
Get-ScheduledTaskInfo -TaskName "SportEhtiyojBashorati"
```

Logni tekshiring:

```powershell
Get-Content ".\logs\bashorat.log" -Tail 50
```

Docker Desktop, PostgreSQL va `.env.docker` sozlamalarini tekshiring.

### 18.4. Superset’da eski natijalar ko‘rinsa

SQL Lab’da quyidagi so‘rovni bajaring:

```sql
SELECT *
FROM public.sport_ehtiyoj_bashorati
ORDER BY reyting;
```

Agar PostgreSQL’da yangi natijalar mavjud bo‘lsa, Superset dataset sxemasini yangilang va dashboard’ni qayta yuklang.

## 19. Xavfsizlik

- `.env` va `.env.docker` fayllari GitHub’ga yuborilmasligi kerak.
- PostgreSQL parollari ochiq kodga yozilmasligi kerak.
- Zaxira SQL va ZIP fayllari repository’ga joylanmasligi kerak.
- `.gitignore` va `.dockerignore` fayllari maxfiy ma’lumotlarni himoya qilish uchun ishlatiladi.
- Docker konteyneriga kerakli muhit o‘zgaruvchilari `--env-file` orqali uzatiladi.

## 20. Loyihaning natijalari

Amaliy sinovlarda tizim O‘zbekistonning 14 ta hududi bo‘yicha ehtiyoj indekslarini hisoblab, PostgreSQL bazasiga muvaffaqiyatli yozdi.

Sinov natijalari:

| Reyting | Hudud | Ehtiyoj indeksi | Ehtiyoj darajasi |
|---:|---|---:|---|
| 1 | Surxondaryo viloyati | 100.00 | Yuqori ehtiyoj |
| 2 | Samarqand viloyati | 83.33 | Yuqori ehtiyoj |
| 3 | Qashqadaryo viloyati | 32.08 | Past ehtiyoj |
| 4 | Navoiy viloyati | 21.88 | Past ehtiyoj |
| 5 | Xorazm viloyati | 20.74 | Past ehtiyoj |
| 6 | Andijon viloyati | 13.65 | Past ehtiyoj |
| 7 | Jizzax viloyati | 12.47 | Past ehtiyoj |
| 8 | Qoraqalpog‘iston Respublikasi | 10.05 | Past ehtiyoj |
| 9 | Toshkent viloyati | 8.06 | Past ehtiyoj |
| 10 | Namangan viloyati | 5.55 | Past ehtiyoj |
| 11 | Sirdaryo viloyati | 3.90 | Past ehtiyoj |
| 12 | Farg‘ona viloyati | 3.28 | Past ehtiyoj |
| 13 | Toshkent shahri | 2.69 | Past ehtiyoj |
| 14 | Buxoro viloyati | 0.00 | Past ehtiyoj |

Sinov davomida quyidagi jarayonlar tasdiqlandi:

- GitHub repository bilan kodlar sinxronlashtirilgan.
- Docker image GitHub manbasidan muvaffaqiyatli yaratilgan.
- Docker konteyneridan PostgreSQL bazasiga ulanish amalga oshirilgan.
- Bashorat modeli 14 ta hudud uchun natijalarni hisoblagan.
- Natijalar PostgreSQL bazasida saqlangan.
- Windows Task Scheduler orqali bashorat avtomatlashtirilgan.
- Apache Superset dashboard’da natijalar muvaffaqiyatli aks ettirilgan.

## 21. Muallif va loyiha havolasi

**Loyiha nomi:** Sport infratuzilmasini tahlil qilish va ehtiyojni bashorat qilish tizimi.

**Dasturlash tili:** Python.

**Ma’lumotlar bazasi:** PostgreSQL.

**Vizualizatsiya:** Apache Superset va Folium.

**Konteynerlash:** Docker.

**Avtomatlashtirish:** Windows Task Scheduler.

**GitHub:** https://github.com/Khusenov7/sport-bashorat-2026

---

*Ushbu loyiha hududiy sport infratuzilmasini tahlil qilish, ehtiyojni baholash va qaror qabul qilish jarayonlarini ma’lumotlarga asoslangan holda qo‘llab-quvvatlash maqsadida ishlab chiqilgan.*