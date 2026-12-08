import geopandas as gpd
import matplotlib.pyplot as plt

wards = gpd.read_file("data/processed/ilorin_wards_utm.gpkg", layer="utm_31")
facilities = gpd.read_file("data/processed/ilorin_phc.gpkg", layer="phc")

fig, ax = plt.subplots(figsize=(7, 8))
wards.plot(ax=ax, color="#E6F2F2", edgecolor="#037E8E")
facilities.plot(ax=ax, color="#094923", markersize=18)
ax.set_title("Primary Health Centre in Ilorin Metropolis")
ax.set_axis_off()

fig.savefig("data/processed/my_map.png",
            dpi=300, bbox_inches="tight")

print("Map saved")