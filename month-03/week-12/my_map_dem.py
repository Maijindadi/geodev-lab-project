import geopandas as gpd
import matplotlib.pyplot as plt
import rasterio
from rasterio.mask import mask

wards = gpd.read_file("data/processed/ilorin_wards_utm.gpkg", layer="utm_31")

with rasterio.open("data/raw/ilorin_dem.tif") as src:
    wards_r = wards.to_crs(src.crs)             
    cells, transform = mask(src, wards_r.geometry, crop=True, filled=False)
    dem = cells[0]
    print("Cropped size:", dem.shape[1], "x", dem.shape[0])
    print("Elevation min / mean / max:", round(float(dem.min()), 1), "/",
          round(float(dem.mean()), 1), "/", round(float(dem.max()), 1))

# map extent from the cropped raster's transform
left = transform.c
top = transform.f
right = left + dem.shape[1] * transform.a
bottom = top + dem.shape[0] * transform.e

fig, ax = plt.subplots(figsize=(8, 8))
image = ax.imshow(dem, cmap="terrain", extent=(left, right, bottom, top))
wards_r.boundary.plot(ax=ax, color="black", linewidth=0.5)
fig.colorbar(image, ax=ax, shrink=0.7, label="Elevation (m)")
ax.set_title("Elevation across the Ilorin wards (DEM)")
ax.set_axis_off()
fig.savefig("month-03/week-12/my_map.png", dpi=300, bbox_inches="tight")
print("Saved month-03/week-12/my_map.png")