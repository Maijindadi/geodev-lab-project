import geopandas as gpd
import numpy as np
import pandas as pd
import rasterio
from rasterio.mask import mask

wards = gpd.read_file("data/processed/ilorin_wards_utm.gpkg", layer="utm_31")
print("Wards:", len(wards))

with rasterio.open("data/raw/ilorin_dem.tif") as src:
    print("DEM CRS:", src.crs, "| Nodata:", src.nodata)
    shapes = wards.to_crs(src.crs).geometry   
    means = []
    for geom in shapes:
        try:
            cells, _ = mask(src, [geom], crop=True, filled=False)
            means.append(float(cells.mean()) if cells.count() > 0 else np.nan)
        except ValueError:                    
            means.append(np.nan)

wards["mean_elev_m"] = np.round(means, 1)
print("Wards with a value:", wards["mean_elev_m"].notna().sum(), "of", len(wards))

table = pd.DataFrame(wards[["ward", "mean_elev_m"]])
table.to_csv("month-03/week-12/ward_mean_elevation.csv", index=False)
print("Saved month-03/week-12/ward_mean_elevation.csv")

print("Highest wards:")
print(table.sort_values("mean_elev_m", ascending=False).head(3))
print("Lowest wards:")
print(table.sort_values("mean_elev_m").head(3))
print("Range across wards (m):", round(table["mean_elev_m"].max() - table["mean_elev_m"].min(), 1))