"""
Script to graph weekly satellite re-entry frequency for the last 10 calendar years (2015-01-01 – 2024-12-31)
using data from Space-Track (observed decays)
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

CSV_FILE = "Satellite_re-entry_data.csv"          
DATE_COL = "DECAY_EPOCH"        # Access the column that contains the re-entry date/time

# Load CSV file containg re-entry frequency data from Space-Track
df = pd.read_csv(CSV_FILE, low_memory=False)

# Basic clean-up (prevents timezone error)
df = df.dropna(subset=[DATE_COL])
df[DATE_COL] = pd.to_datetime(df[DATE_COL], errors="coerce", utc=True)
df[DATE_COL] = df[DATE_COL].dt.tz_localize(None)   

# Target the data from last ten years (2015-2025) 
cutoff_start = pd.Timestamp("2015-01-01")
cutoff_end   = pd.Timestamp("2024-12-31")
df = df[(df[DATE_COL] >= cutoff_start) & (df[DATE_COL] <= cutoff_end)]

# Weekly counts (Monday-starting weeks) 
week_series = df[DATE_COL].dt.to_period("W").value_counts().sort_index()
week_series.index = week_series.index.start_time 

# Plot using matplotlibs
plt.style.use("seaborn-v0_8")
fig, ax = plt.subplots(figsize=(15, 5))
ax.bar(week_series.index, week_series.values, width=5, color="firebrick", label="Observed decays per week")
ax.set_title("Weekly Satellite Decay Frequency (2015-2025)")
ax.set_xlabel("Year")
ax.set_ylabel("Decays / week")
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.set_xlim(cutoff_start, cutoff_end)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()