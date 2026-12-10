import json
from database import hududiy_malumotlarni_olish

# GeoJSON faylidan hudud nomlarini olish
with open("uzbekistan_regional.geojson", encoding="utf-8") as fayl:
    geojson = json.load(fayl)

xarita_hududlari = [
    x["properties"]["ADM1_UZ"]
    for x in geojson["features"]
]

# PostgreSQL bazasidan hudud nomlarini olish
jadval = hududiy_malumotlarni_olish()
baza_hududlari = jadval["hudud"].tolist()

print("\nGEOJSON HUDUDLARI:")
for hudud in xarita_hududlari:
    print("-", hudud)

print("\nPOSTGRESQL HUDUDLARI:")
for hudud in baza_hududlari:
    print("-", hudud)

print("\nJami GeoJSON hududlari:", len(xarita_hududlari))
print("Jami PostgreSQL hududlari:", len(baza_hududlari))
