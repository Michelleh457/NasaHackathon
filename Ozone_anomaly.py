'''
Script to make a bar graphs comparing mean ozone and ozone anomaly between high-emission days and normal days
'''
import pandas as pd
import matplotlib.pyplot as plt

# Load the daily ozone data
ozone = pd.read_csv("ozone_series_complete.csv", parse_dates=["date"])

# Load the high-emission dates
emit = pd.read_csv("High_Al2o3_days.csv", parse_dates=["date"])

# Flag high-emission days and compute means
ozone["is_high_emit"] = ozone["date"].isin(emit["date"])  
high  = ozone[ozone["is_high_emit"]]
other = ozone[~ozone["is_high_emit"]]

# Report
def summarise(df, label):
    return {
        "group": label,
        "n_days": len(df),
        "mean_global_ozone": df["global_mean_du"].mean(),
        "mean_rel_anomaly": df["rel_anomaly_pc"].mean(),
    }

summary = pd.DataFrame([
    summarise(high,  "High Emission"),
    summarise(other, "Other Days")
])

# ---- Plot 1: Mean Global Ozone ----
plt.figure()
plt.bar(summary["group"], summary["mean_global_ozone"])
plt.xlabel("Day Type")
plt.ylabel("Mean Global Ozone (DU)")
plt.title("Mean Global Ozone: High-Emission vs Other Days")
plt.tight_layout()
plt.show()

# ---- Plot 2: Mean Relative Anomaly ----
plt.figure()
plt.bar(summary["group"], summary["mean_rel_anomaly"])
plt.xlabel("Day Type")
plt.ylabel("Mean Relative Anomaly (%)")
plt.title("Mean Relative Ozone Anomaly: High-Emission vs Other Days")
plt.ylim(-0.10,3)
plt.tight_layout()
plt.show()

''' RESULTS
           group  n_days  mean_global_ozone  mean_rel_anomaly
0  high-emission      60            302.814             2.394
1     other-days    7624            293.921            -0.019
'''
