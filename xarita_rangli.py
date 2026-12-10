import json
import pandas as pd
import folium
from database import engine

# 14 ta hudud poligonini PostgreSQL dan olish
sql = """
SELECT
    hudud,
    ehtiyoj_darajasi,
    ehtiyoj_indeksi,
    geojson::jsonb->'geometry' AS geometry
FROM public.sport_ehtiyoj_xarita
WHERE obyekt_turi = 'poligon'
ORDER BY hudud;
"""

df = pd.read_sql(sql, engine)

# GeoJSON FeatureCollection yaratish
features = []

for _, row in df.iterrows():
    geometry = row["geometry"]

    if isinstance(geometry, str):
        geometry = json.loads(geometry)

    feature = {
        "type": "Feature",
        "geometry": geometry,
        "properties": {
            "hudud": row["hudud"],
            "ehtiyoj_darajasi": row["ehtiyoj_darajasi"],
            "ehtiyoj_indeksi": float(row["ehtiyoj_indeksi"])
        }
    }

    features.append(feature)

geojson_data = {
    "type": "FeatureCollection",
    "features": features
}

# O'zbekiston xaritasi
m = folium.Map(
    location=[41.3, 64.5],
    zoom_start=5,
    tiles="OpenStreetMap"
)

# Ehtiyoj darajasiga qarab rang berish
def rang_belgilash(feature):
    daraja = feature["properties"]["ehtiyoj_darajasi"]

    if daraja == "Yuqori ehtiyoj":
        rang = "#dc3545"
    else:
        rang = "#198754"

    return {
        "fillColor": rang,
        "color": "#ffffff",
        "weight": 1.2,
        "fillOpacity": 0.65
    }

# Barcha hududlarni bitta xarita qatlamida chiqarish
folium.GeoJson(
    geojson_data,
    name="Sport infratuzilmasiga ehtiyoj",
    style_function=rang_belgilash,
    highlight_function=lambda feature: {
        "weight": 3,
        "color": "#212529",
        "fillOpacity": 0.85
    },
    tooltip=folium.GeoJsonTooltip(
        fields=[
            "hudud",
            "ehtiyoj_darajasi",
            "ehtiyoj_indeksi"
        ],
        aliases=[
            "Hudud:",
            "Ehtiyoj darajasi:",
            "Ehtiyoj indeksi:"
        ],
        localize=True
    )
).add_to(m)

# Ranglar izohi
legend = """
<div style="
position: fixed;
bottom: 35px;
left: 35px;
z-index: 9999;
background: white;
padding: 12px 16px;
border: 1px solid #999;
border-radius: 6px;
font-size: 14px;">
<b>Ehtiyoj darajasi</b><br>
<span style="color:#dc3545;">■</span> Yuqori ehtiyoj (2 ta hudud)<br>
<span style="color:#198754;">■</span> Past ehtiyoj (12 ta hudud)
</div>
"""

m.get_root().html.add_child(folium.Element(legend))

folium.LayerControl().add_to(m)

# HTML xaritani saqlash
fayl = "sport_ehtiyoj_qizil_yashil.html"
m.save(fayl)

print("Xarita muvaffaqiyatli yaratildi!")
print(f"Jami hududlar: {len(features)}")
print(fayl)

