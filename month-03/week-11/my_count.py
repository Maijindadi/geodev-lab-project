import geopandas as gpd
import pandas as pd


# 1. Load wards (already in UTM) and build facility points
wards = gpd.read_file("data/processed/ilorin_wards_utm.gpkg", layer="utm_31")
table = pd.read_csv("data/raw/phc_facilities.csv")
facilities = gpd.GeoDataFrame(
    table,
    geometry=gpd.points_from_xy(table["longitude"], table["latitude"]),
    crs="EPSG:4326",
).to_crs(wards.crs)

print("Wards CRS:", wards.crs)
print("Facilities:", len(facilities), "| Wards:", len(wards))

# 2. Spatial join: each facility gets the ward it falls in
joined = gpd.sjoin(
    facilities,
    wards[["ward", "geometry"]],
    how="inner",
    predicate="within",
)

# 3. Count per ward with groupby
counts = joined.groupby("ward").size().rename("facilities").reset_index()

# 4. Merge back so EVERY ward has a count, zeros included
result = wards.merge(counts, on="ward", how="left")
result["facilities"] = result["facilities"].fillna(0).astype(int)

# 5. Total-counted check
counted = result["facilities"].sum()
print("Total facilities:", len(facilities), "| Total counted:", counted)
print("Wards with zero facilities:", (result["facilities"] == 0).sum())
print(result[["ward", "facilities"]].sort_values("facilities", ascending=False).head(10))
zero_df = result.loc[result["facilities"] == 0, ["ward", "facilities"]]
print(zero_df.to_string(index=False))