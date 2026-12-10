import json
import pandas as pd
from shapely.geometry import shape
from database import engine


# 1. Ehtiyoj natijalarini PostgreSQL dan olish
natijalar = pd.read_sql(
    "SELECT * FROM public.sport_ehtiyoj_bashorati",
    engine
)


# 2. Hudud nomlarini standartlashtirish
def nomni_standartlash(nom):
    nom = str(nom).casefold().strip()

    for belgi in ["ʻ", "ʼ", "‘", "’", "`", "´", "ʻ"]:
        nom = nom.replace(belgi, "'")

    if nom == "toshkent sh.":
        return "toshkent shahri"

    return nom


natijalar["kalit"] = natijalar["hudud"].apply(
    nomni_standartlash
)

natijalar_lugati = {
    q["kalit"]: q
    for _, q in natijalar.iterrows()
}


# 3. GeoJSON faylini o'qish
with open(
    "uzbekistan_regional.geojson",
    encoding="utf-8"
) as f:
    geojson = json.load(f)


qatorlar = []


# 4. Har bir hududni qayta ishlash
for feature in geojson["features"]:

    nom = feature["properties"]["ADM1_UZ"]
    kalit = nomni_standartlash(nom)

    if kalit not in natijalar_lugati:
        raise ValueError(f"Topilmadi: {nom}")

    r = natijalar_lugati[kalit]

    umumiy = {
        "hudud": r["hudud"],
        "ehtiyoj_indeksi": float(r["ehtiyoj_indeksi"]),
        "ehtiyoj_darajasi": str(r["ehtiyoj_darajasi"]),
        "inshootlar_soni": int(r["inshootlar_soni"]),
        "tashkilotlar_soni": int(r["tashkilotlar_soni"])
    }

    # 5. Ehtiyoj indeksiga qarab rang tanlash
    ball = float(r["ehtiyoj_indeksi"])

    if ball >= 67:
        rang = [220, 53, 69, 230]
    elif ball >= 34:
        rang = [255, 193, 7, 230]
    else:
        rang = [25, 135, 84, 230]

    # 6. Geometriyani standart GeoJSON formatiga o'tkazish
    geometriya = feature["geometry"]

    if "geometries" in geometriya:
        geometries = geometriya["geometries"]

        koordinatalar = []

        for g in geometries:
            if g["type"] == "Polygon":
                koordinatalar.append(g["coordinates"])
            elif g["type"] == "MultiPolygon":
                koordinatalar.extend(g["coordinates"])

        geometriya = {
            "type": "MultiPolygon",
            "coordinates": koordinatalar
        }

    feature["geometry"] = geometriya

    # Rang xususiyatlari
    feature["properties"]["fillColor"] = rang
    feature["properties"]["strokeColor"] = [
        255, 255, 255, 255
    ]

    # 7. Poligonni shakllantirish
    poligon = dict(umumiy)
    poligon["geojson"] = json.dumps(
        feature,
        ensure_ascii=False
    )
    poligon["obyekt_turi"] = "poligon"

    qatorlar.append(poligon)

    # 8. Hudud markazidagi nom nuqtasi
    markaz = shape(
        feature["geometry"]
    ).representative_point()

    nuqta_feature = {
        "type": "Feature",
        "properties": {
            "hudud": r["hudud"]
        },
        "geometry": {
            "type": "Point",
            "coordinates": [
                markaz.x,
                markaz.y
            ]
        }
    }

    nuqta = dict(umumiy)
    nuqta["geojson"] = json.dumps(
        nuqta_feature,
        ensure_ascii=False
    )
    nuqta["obyekt_turi"] = "nuqta"

    qatorlar.append(nuqta)


# 9. PostgreSQL ga saqlash
jadval = pd.DataFrame(qatorlar)

assert len(jadval) == 28, (
    f"Kutilgan 28 ta obyekt o'rniga {len(jadval)} ta obyekt yaratildi!"
)

assert (
    jadval["obyekt_turi"] == "poligon"
).sum() == 14

jadval.to_sql(
    name="sport_ehtiyoj_xarita",
    con=engine,
    schema="public",
    if_exists="replace",
    index=False
)


# 10. Natijani tekshirish
print("\nXARITA JADVALI YANGILANDI!")
print("=" * 45)

print("Jami obyektlar:", len(jadval))
print(
    "Poligonlar:",
    (jadval["obyekt_turi"] == "poligon").sum()
)
print(
    "Nom nuqtalari:",
    (jadval["obyekt_turi"] == "nuqta").sum()
)

print("\nHududlar bo'yicha ranglar:")
print(
    jadval[jadval["obyekt_turi"] == "poligon"][
        ["hudud", "ehtiyoj_indeksi", "ehtiyoj_darajasi"]
    ].to_string(index=False)
)
