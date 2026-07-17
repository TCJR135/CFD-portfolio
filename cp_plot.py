"""
Cp Distribution Plotter for OpenFOAM Cases
==========================================
Template script for plotting pressure coefficient distribution
from OpenFOAM surface sampling data.

Usage: python cp_plot.py

Adapt the USER INPUTS section for each new case.
"""

import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================================
# USER INPUTS - adapt these for each case
# ============================================================

# Path to the sampled pressure data
data_file = '/home/theor/airFoil2D/postProcessing/sampleDict/308/p_airfoilSurface.raw'

# Output path for the saved plot
output_file = '/home/theor/airFoil2D/Cp_distribution.png'

# Case description for plot title
case_title = 'NACA Airfoil at 8 degrees AoA'

# Flow conditions
U_inf = 26.0        # freestream velocity (m/s)
rho   = 1.225       # air density (kg/m3)
p_inf = 0.0         # reference pressure - 0 for OpenFOAM gauge pressure

# Geometry
chord = 35.0        # chord length (m) - check from checkMesh bounding box
x_min = -17.5       # leading edge x coordinate

# ============================================================
# PROCESSING - no changes needed below this line
# ============================================================

# Load data
print(f"Loading data from: {data_file}")
data = np.loadtxt(data_file, comments='#')

# Filter to one z-plane only (z=0)
z_values = np.unique(data[:, 2])
data = data[data[:, 2] == z_values[0]]
print(f"Loaded {len(data)} surface points")

# Extract columns
x = data[:, 0]
y = data[:, 1]
p = data[:, 3]

# Normalise x to chord fraction
x_c = (x - x_min) / chord

# Calculate dynamic pressure and Cp
q_inf = 0.5 * rho * U_inf**2
Cp = (p - p_inf) / q_inf

# Split upper and lower surface by y coordinate
upper = y > 0
lower = y <= 0

# Sort each surface by x/c
upper_idx = np.argsort(x_c[upper])
lower_idx = np.argsort(x_c[lower])

print(f"Upper surface points: {upper.sum()}")
print(f"Lower surface points: {lower.sum()}")
print(f"Min Cp: {Cp.min():.3f}  Max Cp: {Cp.max():.3f}")

# ============================================================
# PLOTTING
# ============================================================

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(x_c[upper][upper_idx], Cp[upper][upper_idx],
        'b-', linewidth=2, label='Upper surface')
ax.plot(x_c[lower][lower_idx], Cp[lower][lower_idx],
        'r-', linewidth=2, label='Lower surface')

# Invert y axis (standard Cp plot convention)
ax.invert_yaxis()

# Formatting
ax.set_xlabel('x/c', fontsize=12)
ax.set_ylabel('Cp', fontsize=12)
ax.set_title(f'Pressure Coefficient Distribution\n{case_title}', fontsize=13)
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3)
ax.set_xlim(0, 1)

# Add annotations
ax.axhline(y=0, color='k', linewidth=0.5, linestyle='--')
ax.text(0.02, 0.98, f'U∞ = {U_inf} m/s\nρ = {rho} kg/m³',
        transform=ax.transAxes, fontsize=9,
        verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()

# Save and show
plt.savefig(output_file, dpi=150, bbox_inches='tight')
print(f"Plot saved to: {output_file}")
plt.show()
