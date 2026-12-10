import json
from shapely.geometry import shape

with open(
    "uzbekistan_regional.geojson",
    encoding="utf-8"
) as fayl:
    geojson = json.load(fayl)

print("HUDUDLARNING MARKAZIY NUQTALARI")
print("=" * 60)

for feature in geojson["features"]:
    hudud = feature["properties"]["ADM1_UZ"]

    poligon = shape(feature["geometry"])
    markaz = poligon.representative_point()

    print(
        f"{hudud}: "
        f"longitude={markaz.x:.5f}, "
        f"latitude={markaz.y:.5f}"
    )
