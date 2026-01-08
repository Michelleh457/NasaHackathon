"""
Parse every OMTO3e HE5 file from 2015-2025 and return: date, global-mean total ozone (DU), relative-anomaly (%)
"""

import os
import datetime as dt
import pandas as pd
import numpy as np
import h5py  # pip install h5py

IN_DIR   = r"C:\Users\miche\Downloads\OMTO3e_004-20251214_011752"   # folder with downloaded files from NASA EarthData
OUT_FILE = "ozone_series_complete.csv"

# Get date from HE5 files
def date_from_filename(path):
    basename = os.path.basename(path)
    date_chunk = basename.split("_")[2]  
    year, month, day = int(date_chunk[:4]), int(date_chunk[5:7]), int(date_chunk[7:9])
    return dt.date(year, month, day)

def du_from_file(path):
    """Global-mean DU; skips corrupt HE5 files."""
    try:
        with h5py.File(path, "r") as h:
            data = h["/HDFEOS/GRIDS/OMI Column Amount O3/Data Fields/ColumnAmountO3"][:]
            data = np.where(data < 0, np.nan, data)
            return np.nanmean(data)
    except (OSError, KeyError):        # corrupt file or missing dataset
        print("bad file skipped:", os.path.basename(path))
        return np.nan                 

# Store all files in a list
all_files = []
for root, _, files in os.walk(IN_DIR):
    for f in files:
        if f.lower().endswith(".he5"):
            all_files.append(os.path.join(root, f))
if not all_files:
    raise FileNotFoundError("No HE5 files found under " + IN_DIR)

# Build the dataframe
dates = [date_from_filename(f) for f in all_files]
duvals = [du_from_file(f) for f in all_files]
df_all = pd.DataFrame({"date": dates, "du": duvals})
df_all["date"] = pd.to_datetime(df_all["date"]) 
df_all["doy"]  = df_all["date"].dt.strftime("%j").astype(int)
df_all["year"] = df_all["date"].dt.year

# Climatology
clim_years = sorted(df_all.year.unique())
clim = df_all.groupby("doy").du.mean()

# Anomaly
out_rows = []
for _, row in df_all.iterrows():
    clim_du = clim.loc[row.doy]
    anom = 100 * (row.du - clim_du) / clim_du
    out_rows.append({"date": row.date, "global_mean_du": row.du, "rel_anomaly_pc": anom})

# Save in csv
out_rows = [r for r in out_rows if not np.isnan(r["global_mean_du"])]
pd.DataFrame(out_rows).to_csv(OUT_FILE, index=False)