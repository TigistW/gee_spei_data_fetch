import pandas as pd
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pathlib import Path
import numpy as np

router = APIRouter()

points_df = pd.read_csv("app/data/woreda_points_5km_geojson_filtered_new.csv")
CACHE_FILE = Path("app/cache/spei_cache.parquet")

class WoredaRequest(BaseModel):
    woreda_name: str
    months: int = 24

class SPEIRequest(BaseModel):
    lat: float
    lon: float
    months: int = 24

# --- Dummy SPEI generator ---
def get_spei(req: SPEIRequest):
    """Generate dummy SPEI values in range [-2, 2]"""
    return np.round(np.random.uniform(-2, 2, req.months), 2).tolist()

# --- Load or initialize cache ---
if CACHE_FILE.exists():
    cache_df = pd.read_parquet(CACHE_FILE)
else:
    cache_df = pd.DataFrame(columns=["WOREDA_NAME", "lat", "lon", "spei"])

# --- Helper: update cache ---
def add_to_cache(lat, lon, woreda_name, months):
    spei_values = get_spei(SPEIRequest(lat=lat, lon=lon, months=months))
    new_row = pd.DataFrame([{
        "WOREDA_NAME": woreda_name,
        "lat": lat,
        "lon": lon,
        "spei": spei_values
    }])
    global cache_df
    cache_df = pd.concat([cache_df, new_row], ignore_index=True)
    CACHE_FILE.parent.mkdir(exist_ok=True)
    cache_df.to_parquet(CACHE_FILE, index=False)
    return spei_values

# --- API endpoint ---
@router.post("/spei/woreda")
def get_spei_woreda(req: WoredaRequest):
    rows = points_df[points_df["WOREDA_NAME"] == req.woreda_name]
    if rows.empty:
        raise HTTPException(status_code=404, detail="Woreda not found")

    results = []
    for _, row in rows.iterrows():
        lat, lon = row["lat"], row["lon"]

        # check cache
        cached = cache_df[(cache_df["lat"] == lat) & (cache_df["lon"] == lon)]
        if not cached.empty:
            spei_values = cached.iloc[0]["spei"]
        else:
            spei_values = add_to_cache(lat, lon, req.woreda_name, req.months)

        results.append({
            "lat": lat,
            "lon": lon,
            "spei": spei_values
        })

    return {"woreda_name": req.woreda_name, "points": results}
