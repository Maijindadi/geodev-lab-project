import geopandas as gpd
import pandas as pd


# 1. Load wards and build facility points
wards = gpd.read_file("data/processed/ilorin_wards_utm.gpkg", layer="utm_31")
table = pd.read_csv("data/raw/phc_facilities.csv")
facilities = gpd.GeoDataFrame(
    table,
    geometry=gpd.points_from_xy(table["longitude"], table["latitude"]),
    crs="EPSG:4326",
).to_crs(wards.crs)
print("Wards CRS:", wards.crs)
print("Facilities:", len(facilities), "| Wards:", len(wards))

# 2. Buffer 2 km around each facility, then dissolve into one coverage shape
reach_m = 2000
buffers = facilities[["geometry"]].copy()
buffers["geometry"] = facilities.buffer(reach_m)
coverage = buffers.dissolve()
print("Coverage area (km2):", round(coverage.area.iloc[0] / 1_000_000, 1))

# 3. Overlay difference: the parts of each ward not within 2 km of a facility
gap = gpd.overlay(wards[["ward", "geometry"]], coverage[["geometry"]], how="difference")
gap["gap_km2"] = gap.area / 1_000_000
print("Wards with some uncovered area:", gap["ward"].nunique(), "of", len(wards))

# 4. Percent of each ward beyond 2 km 
result = wards.copy()
result["area_km2"] = result.area / 1_000_000
gap_by_ward = gap.groupby("ward")["gap_km2"].sum()
result["gap_km2"] = result["ward"].map(gap_by_ward).fillna(0)
result["pct_beyond_2km"] = (result["gap_km2"] / result["area_km2"] * 100).round(1)

# 5. Check and results
print("Percentages between 0 and 100:", result["pct_beyond_2km"].between(0, 100).all())
print("Total uncovered area (km2):", round(result["gap_km2"].sum(), 1), "of", round(result["area_km2"].sum(), 1))
print(result[["ward", "area_km2", "pct_beyond_2km"]].sort_values("pct_beyond_2km", ascending=False).head(10))

# 6. Save the uncovered areas as a layer 
gap.to_file("data/processed/ilorin_coverage_gap.gpkg", layer="coverage_gap")

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 8))
wards.plot(ax=ax, color="#EEEEEE", edgecolor="grey", linewidth=0.4)
gap.plot(ax=ax, color="#D7191C")
facilities.plot(ax=ax, color="#0B1F33", markersize=12)
ax.set_title("Areas more than 2 km from a facility")
ax.set_axis_off()
fig.savefig("month-03/week-11/uncovered_areas_map.png", dpi=300, bbox_inches="tight")
print("Saved maps to month-03/week-11/")