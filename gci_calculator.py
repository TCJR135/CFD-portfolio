"""
Grid Convergence Index (GCI) Calculator
========================================
Calculates GCI following the method of Roache (1994),
as recommended by ASME and AIAA for CFD validation.
"""

import numpy as np

# ============================================================
# USER INPUTS
# ============================================================

# Cell counts for each mesh (coarse, medium, fine)
N1 = 171520   # fine
N2 = 42880    # medium
N3 = 10720    # coarse

# Results for each mesh (fine, medium, coarse)
# Cl
f1_cl = 1.5758
f2_cl = 1.6836
f3_cl = 1.7015

# Cd
f1_cd = 0.04844
f2_cd = 0.04580
f3_cd = 0.05148

# Safety factor (1.25 for 3+ meshes, 3.0 for 2 meshes)
Fs = 1.25

# ============================================================
# GCI CALCULATION
# ============================================================

def calculate_gci(N1, N2, N3, f1, f2, f3, Fs, variable_name):
    print(f"\n{'='*50}")
    print(f"GCI Analysis: {variable_name}")
    print(f"{'='*50}")

    # Grid refinement ratios (in 2D, ratio = sqrt(N_coarse/N_fine))
    r21 = np.sqrt(N2 / N1)  # medium to fine
    r32 = np.sqrt(N3 / N2)  # coarse to medium

    print(f"Grid refinement ratio r21 = {r21:.4f}")
    print(f"Grid refinement ratio r32 = {r32:.4f}")

    # Relative differences
    e21 = f2 - f1  # medium minus fine
    e32 = f3 - f2  # coarse minus medium

    print(f"\nDifference fine to medium (e21)   = {e21:.6f}")
    print(f"Difference medium to coarse (e32) = {e32:.6f}")

    # Apparent order of convergence
    # Solved iteratively but simplified here
    if abs(e32/e21) <= 0 or e32/e21 == 1:
        print("WARNING: Cannot calculate order of convergence")
        return

    try:
        p = abs(np.log(abs(e32/e21)) / np.log(r21))
    except:
        print("WARNING: Could not compute order of convergence")
        return

    print(f"\nApparent order of convergence p = {p:.4f}")
    print("(Expected ~2 for second-order schemes)")

    # Richardson extrapolation - estimated exact solution
    f_exact = f1 + (f1 - f2) / (r21**p - 1)
    print(f"\nRichardson extrapolated value = {f_exact:.6f}")

    # GCI for fine and medium meshes
    GCI_fine   = Fs * abs(e21/f1) / (r21**p - 1) * 100
    GCI_medium = Fs * abs(e32/f2) / (r32**p - 1) * 100

    print(f"\nGCI (fine mesh)   = {GCI_fine:.2f}%")
    print(f"GCI (medium mesh) = {GCI_medium:.2f}%")

    # Convergence check
    ratio = GCI_medium / (r21**p * GCI_fine)
    print(f"\nAsymptotic convergence ratio = {ratio:.4f}")
    if abs(ratio - 1.0) < 0.1:
        print("Solution is in the ASYMPTOTIC range of convergence")
    else:
        print("Solution is NOT yet in the asymptotic range - further refinement recommended")

    print(f"\nSummary for {variable_name}:")
    print(f"  Fine mesh value:              {f1:.6f}")
    print(f"  Extrapolated 'exact' value:   {f_exact:.6f}")
    print(f"  Numerical uncertainty (GCI):  {GCI_fine:.2f}%")

# Run analysis
print("Grid Convergence Index Analysis")
print("Airfoil case - k-omega SST")
print(f"Meshes: {N3} / {N2} / {N1} cells")
print(f"Safety factor Fs = {Fs}")

calculate_gci(N1, N2, N3, f1_cl, f2_cl, f3_cl, Fs, "Lift Coefficient (Cl)")
calculate_gci(N1, N2, N3, f1_cd, f2_cd, f3_cd, Fs, "Drag Coefficient (Cd)")
