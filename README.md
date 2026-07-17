# CFD Portfolio

A collection of computational fluid dynamics simulations and analysis
performed using OpenFOAM v2606, ParaView, and Python.

## About

Aerospace engineering graduate with a background in supportability engineering,
developing CFD skills with the aim of returning to aerodynamics and propulsion
design roles. All simulations performed on a personal Linux workstation.

## Cases

### 1. NACA Airfoil — Grid Convergence Study
- **Solver:** simpleFoam (steady-state incompressible RANS)
- **Turbulence model:** k-omega SST
- **Key skills:** Mesh refinement, GCI analysis, force coefficient extraction,
  Cp distribution plotting, technical report writing
- **Files:** CFD_Report.pdf, convergence_plot.png, Cp_distribution.png

## Tools
- OpenFOAM v2606
- ParaView
- Python (NumPy, Matplotlib, ReportLab)
- Linux (CachyOS / Arch)

## Scripts
- `cp_plot.py` — plots Cp distribution from OpenFOAM surface sampling data
- `gci_calculator.py` — calculates Grid Convergence Index for mesh refinement studies
- `generate_report_pdf.py` — generates PDF technical reports from CFD results
