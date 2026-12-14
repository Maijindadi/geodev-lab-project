import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

INPUT_FOLDER = Path("data/processed/my_points")
FILE_PATTERN = "*.gpkg"   
OUTPUT_FOLDER = Path("data/processed/ward_counts")
WARDS_FILE = Path("data/processed/ilorin_wards_utm.gpkg")
WARDS_LAYER = "utm_31"
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch_run.log")
WORKING_CRS = "EPSG:32631"
OVERWRITE = False

LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler(LOG_FILE, mode="w"), logging.StreamHandler()],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)


def load_facilities(path):
    """Read one LGA facility layer and put it in the working CRS."""
    points = gpd.read_file(path)
    if points.empty:
        raise ValueError(f"{path.name} has no features")
    if points.crs is None:
        raise ValueError(f"{path.name} has no CRS; set it before counting")
    return points.to_crs(WORKING_CRS)


def count_by_ward(points, wards):
    """Count the points inside each ward, with zeros for empty wards."""
    joined = gpd.sjoin(
        points, wards[["ward", "geometry"]], how="inner", predicate="within"
    )
    counts = joined.groupby("ward").size().rename("facilities").reset_index()
    result = wards[["ward"]].merge(counts, on="ward", how="left")
    result["facilities"] = result["facilities"].fillna(0).astype(int)
    return result


def process_one(path, wards):
    out_path = OUTPUT_FOLDER / f"{path.stem}_ward_counts.csv"
    if out_path.exists() and not OVERWRITE:
        logging.info("Skipping %s, output already exists", path.name)
        return {"file": path.name, "status": "skipped", "facilities": None, "counted": None}

    points = load_facilities(path)
    result = count_by_ward(points, wards)
    result.to_csv(out_path, index=False)
    counted = int(result["facilities"].sum())
    if counted == 0:
        logging.warning("%s: no facilities fall inside these wards (check the file)", path.name)
    logging.info("Counted %s: %d of %d facilities inside wards", path.name, counted, len(points))
    return {"file": path.name, "status": "done", "facilities": len(points), "counted": counted}


def main():
    start = time.perf_counter()
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    wards = gpd.read_file(WARDS_FILE, layer=WARDS_LAYER)
    if "ward" not in wards.columns:
        raise ValueError(f"{WARDS_FILE.name} has no 'ward' column; cannot count per ward")
    wards = wards.to_crs(WORKING_CRS)

    files = sorted(INPUT_FOLDER.glob(FILE_PATTERN))
    if not files:
        raise FileNotFoundError(f"No {FILE_PATTERN} files found in {INPUT_FOLDER}")

    results = []
    for path in files:
        try:
            results.append(process_one(path, wards))
        except Exception as error:
            logging.error("Failed on %s: %s", path.name, error)
            results.append({"file": path.name, "status": "failed", "facilities": None, "counted": None})

    summary = pd.DataFrame(results)
    summary["facilities"] = summary["facilities"].astype("Int64")
    summary["counted"] = summary["counted"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)
    elapsed = time.perf_counter() - start
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
    print(summary)


if __name__ == "__main__":
    main()