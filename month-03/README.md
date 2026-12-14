# Month 3: Geospatial Python and automation

## The question
Which wards in Ilorin are furthest from a primary health centre, and how many people live in them?

## What the pipeline does
The pipeline (`month-03/week-14/my_pipeline.py`, using the functions in `my_ward_tools.py`) turns raw ward, facility, population and elevation data into one analysis-ready ward dataset. It runs five stages in order:

1. **Load:** reads the ward boundaries, the primary health centre (PHC) CSV, the population table and logs how many rows each has.
2. **Prepare:** reprojects the wards and facilities to EPSG:32631 (UTM zone 31N) and repairs invalid geometry.
3. **Analyse:** adds the indicators below and joins the population table on cleaned ward names.
4. **Check:** confirms every facility is counted exactly once, every percentage is between 0 and 100, and every ward has an elevation, and logs a warning if not.
5. **Export:** writes the ward dataset (GeoPackage and CSV) and a map of facility reach.

Indicators per ward: `area_km2`, `facilities`, `nearest_km` (distance from the ward centre to the nearest facility), `pct_beyond_2km` (share of the ward more than 2 km from any facility), `mean_elev_m`, `pop_est` and `people_per_facility`.

## How to run it
1. Clone the repository and run `uv sync` to install the environment.
2. Put the input files in place (see data-notes.md for sources).
3. From the repository root: `uv run month-03/week-14/pipeline.py`

## Inputs
| File | Source | Notes |
|---|---|---|
| `data/processed/ilorin_wards_utm.gpkg` (layer `utm_31`) | GRID-3| 35 wards, EPSG:32631 |
| `data/raw/phc_facilities.csv` | GRID-3 | 69 facilities, `longitude` and `latitude` columns |
| `data/raw/ilorin_wards_pops.csv` | estimation | Ward population estimate (`pop_est`), joined by ward name |
| `data/raw/ilorin_dem.tif` | USGS | Elevation raster, used for mean elevation per ward |

## Outputs
| File | What it holds |
|---|---|
| `month-03/week-14/outputs/ward_indicators.gpkg` | Wards with all indicators |
| `month-03/week-14/outputs/ward_indicators.csv` | The same table without geometry |
| `month-03/week-14/outputs/facility_reach_map.png` | Map of the percentage of each ward beyond 2 km of a facility |
| `month-03/week-14/outputs/pipeline.log` | Log of the run, including check results and warnings |

## Findings
2 of 35 wards have no PHC inside them. 

## Limitations
The reach indicators use straight-line distance, with a 2 km buffer, not real travel routes. A facility 2 km away across a river or without a connecting road counts as covered even though it may be hard to reach. The buffer treats all facilities equally, ignoring size, staffing and opening hours, and the percentage beyond 2 km is based on land area, not on where people actually live inside each ward. `nearest_km` measures from the ward centre, which may not match where most residents live. Population is joined by ward name, so spelling differences can leave a ward without a figure. The results describe geographic proximity, not real access to care.

## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline