# Week 12: Rasters (Ilorin metropolis wards)

## What I did
- `my_inspect.py`: ran the raster inspection checklist on the DEM (`data/raw/ilorin_dem.tif`).
- `my_index.py`: not completed yet. No Landsat scene was available
- `my_zonal.py`: mean DEM elevation per ward, saved as `ward_mean_elevation.csv`.
- `my_map_dem.py`: elevation map with a colour bar, saved as `my_map.png`.


## Inspection check
Width × resolution compared with right − left: 3601 x 3601 match, with the two numbers printed by `my_inspect.py`. The DEM covers all wards: 35. CRS: EPSG:4326. Nodata value: -32767.0

## Zonal results
Mean elevation per ward ranges from  268.5 m to 366.0 m, a spread of  111.4 m. The highest wards are Akanbi II and the lowest are Marafa/Pepele.

