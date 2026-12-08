import geopandas as gpd 

wards = gpd.read_file("data/processed/ilorin_wards_utm.gpkg", layer="utm_31")
print("CRS:", wards.crs)

wards["area_wrong"] = wards.area
print(wards[["ward", "area_wrong"]].head())
print("Suggested UTM:", wards.estimate_utm_crs())
wards["area_km2"] = wards.area / 1_000_000
print(wards[["ward", "area_km2"]].head(3))
print("Ilorin Metropolis Total:", round(wards["area_km2"].sum(), 1), "km²")