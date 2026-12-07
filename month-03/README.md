# Month 3: Geospatial Python and automation

## The question
Which wards in my LGA are furthest from a
health facility, and how many people live in them?

## What the pipeline does
1. **Load:** reads the ward boundaries, the health facility CSV and the population table, and logs how many rows each has.
2. **Prepare:** reprojects the wards and facilities to EPSG:32631 and repairs invalid geometry.
3. **Analyse:** adds the indicators below and joins the population table on cleaned ward names.
4. **Check:** confirms every facility is counted exactly once and every percentage lies between 0 and 100, and logs a warning if not.
5. **Export:** writes the ward dataset (GeoPackage and CSV) and a map of facility reach to the outputs folder.


## How to run it
1. Clone the repository and run `uv sync` to install the environment.
2. Put the input files in place (see data-notes.md for sources).
3. From the repository root: `uv run month-03/week-14/pipeline.py`

## Inputs
| File | Source | Notes |
|---|---|---|

## Outputs
| File | What it holds |
|---|---|

## Findings
Three or four sentences on what the outputs show. Use numbers.

## Limitations
These indicators describe geographic access, not actual access to care, and they have limits:

- **Straight-line distance, not travel.** `nearest_km` and `pct_beyond_2km` use distance as the crow flies. They ignore roads, rivers, terrain, transport cost and travel time, so a facility 2 km away across a river may be harder to reach than one 4 km away on a good road.
- **The ward centre stands in for everyone.** `nearest_km` measures from the centroid, but people do not live at the centroid. In a large or irregularly shaped ward, the real distance for many residents will differ.
- **Area is not population.** `pct_beyond_2km` is a share of land area. A ward can be 80% beyond 2 km while most residents live in the covered 20%, or the reverse. The indicators do not locate where people actually live inside a ward.
- **All facilities count equally.** The counts do not distinguish a clinic from a hospital, nor consider opening hours, staffing, equipment or capacity.
- **The 2 km threshold is a choice.** It is a fixed setting (`REACH_M`), not a standard for every area. Results change if it changes.
- **Data quality limits everything.** Missing or wrongly placed facilities in the CSV, outdated coordinates, and facilities outside the ward boundaries all affect the results. The check stage warns about the last case only.
- **Names can fail to match.** Population is joined by ward name, so spelling differences can leave some wards without a population figure. The pipeline logs how many matched.
- **Rasters add their own uncertainty.** Mean elevation and NDVI depend on the resolution and acquisition date of the source rasters, and NDVI varies by season.
- **Ward averages hide variation.** Summarising by ward can mask differences within a ward, and results depend on where the boundaries are drawn.

## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline