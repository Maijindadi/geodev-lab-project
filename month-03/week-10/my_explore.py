import geopandas as gpd

gpkg_path = "data/processed/ilorin_wards_utm.gpkg"
print(gpd.list_layers(gpkg_path))

ward = gpd.read_file(gpkg_path, layer="utm_31")

print(ward.head())
print("rows and columns:", ward.shape)
print(ward.geom_type.value_counts())
print("CRS:", ward.crs)
print("Bounds:", ward.total_bounds)