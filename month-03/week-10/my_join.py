import geopandas as gpd
import pandas as pd

wards = gpd.read_file("data/processed/ilorin_wards_utm.gpkg", layer="utm_31")
pop = pd.read_csv("data/raw/ilorin_wards_pops.csv")

first_try = wards.merge(
    pop[["ward", "pop_est"]],
    left_on="ward",
    right_on="ward",
    how="left",
)
matched = first_try["pop_est"].notnull().sum()
print(f"Matched on first try: {matched} of {len(wards)}")


def clean_name(name):
    if pd.isna(name):
        return ""
    cleaned = str(name).upper().replace("-", " ")
    return " ".join(cleaned.split())


wards["join_key"] = wards["ward"].apply(clean_name)
pop["join_key"] = pop["ward"].apply(clean_name)

joined = wards.merge(
    pop[["join_key", "pop_est"]].drop_duplicates(subset=["join_key"]),
    on="join_key",
    how="left",
)
matched_after = joined["pop_est"].notnull().sum()
print(f"Matched after cleaning: {matched_after} of {len(wards)}")
print(joined[["ward", "pop_est"]].head())