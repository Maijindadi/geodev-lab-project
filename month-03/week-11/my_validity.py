import geopandas as gpd
from shapely.validation import explain_validity


# 1. Load wards 
wards = gpd.read_file("data/processed/ilorin_wards_utm.gpkg", layer="utm_31")
print("Wards:", len(wards), "| CRS:", wards.crs)

# 2. Count invalid geometries before fixing
invalid_before = (~wards.is_valid).sum()
print("Invalid geometries before:", invalid_before)

if invalid_before == 0:
    print("No invalid geometries found, nothing to fix")
else:
    # 3. Show which wards are invalid and why
    bad = wards[~wards.is_valid]
    for _, row in bad.iterrows():
        print(" -", row["ward"], ":", explain_validity(row.geometry))

# 4. Fix with make_valid
wards["geometry"] = wards.make_valid()

# 5. Count again after fixing
invalid_after = (~wards.is_valid).sum()
print("Invalid geometries after:", invalid_after)
print("Fixed:", invalid_before - invalid_after, "| Still invalid:", invalid_after)