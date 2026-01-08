'''
Script to plot comparison of ozone levels with and without Montreal protocol, and the track we are on right now. 
'''

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.interpolate import interp1d

# Years for benchmarks
years_bench = [1960, 1970, 1980, 1990, 2000, 2010, 2020, 2030, 2040, 2050, 2060, 2065, 2080, 2100]

# Global Mean Column Ozone (Dobson Units) - Estimates based on Newman et al. (2009)
ozone_with = [310, 305, 300, 292, 290, 293, 296, 298, 300, 304, 308, 310, 318, 325]
ozone_without = [310, 305, 300, 285, 270, 260, 249, 200, 160, 125, 105, 99, 95, 90]

# Interpolate for smoother curves
years_smooth = np.linspace(1960, 2100, 200)
f_with = interp1d(years_bench, ozone_with, kind='cubic')
f_without = interp1d(years_bench, ozone_without, kind='cubic')

ozone_with_smooth = f_with(years_smooth)
ozone_without_smooth = f_without(years_smooth)

# --- SATELLITE DELAY EQUATION ---
satellite_drag = 7 / (1 + np.exp(-0.1 * (years_smooth - 2040)))
ozone_actual_reality = ozone_with_smooth - satellite_drag # Current Reality = Ideal Path - Satellite Drag

# Plot with matplotlibs
plt.figure(figsize=(10, 6))
plt.axhline(y=300, color='orange', linestyle='--', alpha=0.5, label= "Pre-1980s Ozone Recovery Target") # Add threshold line for 'pre-1980s Recovery Target' (300 DU)
plt.plot(years_smooth, ozone_with_smooth, label='With Montreal Protocol (Expected)', color='blue', linewidth=2.5)
plt.plot(years_smooth, ozone_without_smooth, label='Without Montreal Protocol ("World Avoided")', color='red', linestyle='--', linewidth=2.5)
plt.plot(years_smooth, ozone_actual_reality, label='Current Reality (With Satellite Surge)', color='royalblue', linestyle='-', linewidth=2.5, alpha=0.8)
plt.title('Comparison of Global Ozone Levels With and Without Montreal Protocol', fontsize=14, fontweight='bold', pad=20)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Global Mean Total Column Ozone (DU)', fontsize=12)
plt.grid(True, which='both', linestyle='--', alpha=0.5)
plt.legend(loc='lower left', fontsize=11)
plt.ylim(0, 350)
plt.xlim(1960, 2100)
plt.tight_layout()
plt.show()