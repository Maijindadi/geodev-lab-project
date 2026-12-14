# geodev-lab-project
Which wards within Ilorin metroplois has the largest population

Built over 12 months with Geodev Africa, Cohort One

See Project_brief for more info












## Month 2: Development Environment and Early Python
- Week 5: Setup Python, vs code and the terminal. hello.py. runs

- Week 6: set up the project with uv and added pandas. check.py prints the pandas version.

- Week 7: analyse.py reads wards.csv, converts each area and classifies each ward.
  
- Week 8: inspect_data.py summaries the DBH and height of my sample trees

- Week 9: summary.py summarises the inspect_data in week 8 


## Month 3: geospatial Python and automation 
- Week 10: GeoPandas exploration, join and maps
-  Week 11: CRS and spatial operations. Reprojected to EPSG:[32631] and measured distance in nearest facilities in km.
- Week 12: Rasters. Computed ndvi for ibadan north and summarised it per wards.
- Week 13: Batch processing. my_batch.py processes count facilities per ward for every lga in a folder and logs each run.
- Week 14: Pipeline. One command builds `area_km2`, `facilities`, `nearest_km` (distance from the ward centre to the nearest facility), `pct_beyond_2km` (share of the ward more than 2 km from any facility), `mean_elev_m`, `pop_est` and `people_per_facility`. 

