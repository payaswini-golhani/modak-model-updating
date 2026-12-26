# Modak Model Updating

This repository will support a reproduction of the structural model updating study by Modak, Kundra, and Nakra (2002). The goal is to build and validate a beam finite element model, compare two updating methods, and document the effects of available modal data on the comparison.

## Reference

S. V. Modak, T. K. Kundra, and B. C. Nakra, “Comparative study of model updating methods using simulated experimental data,” *Computers & Structures*, 80(5–6), 437–447, 2002. [DOI](https://doi.org/10.1016/S0045-7949(02)00017-2).

The paper compares inverse eigensensitivity and response function methods using simulated experimental data. The [reproduction log](report/reproduction_log.md) records the model interpretation and remaining uncertainties.

## Repository structure

```text
src/          Python package for the beam model, updating methods, and metrics
tests/        Unit tests and import checks
experiments/  Experiment drivers and parameter studies
abaqus/       Abaqus input files and simulation scripts
results/      Generated numerical results and plots (ignored by Git)
report/       Research notes, figures, and report material
```

## Windows setup

Open the repository folder in VS Code and select a Python interpreter. In PowerShell, create and activate a virtual environment, then install dependencies.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If activation is unavailable, use `.\.venv\Scripts\python.exe` in place of `python` in the commands below.

## Running and testing

Run commands from the repository root.

```powershell
python -m pytest
python -c "import src.fe_beam, src.iesm, src.rfm, src.metrics"
```

Run the beam element, assembly, and analytical frequency comparison with

```powershell
python src/fe_beam.py
```

The tests include beam matrix and modal validation. IESM and RFM remain unimplemented.

## Thickness comparison

Run the nominal example from the repository root

```powershell
python experiments/compare_thickness.py
```

The default comparison uses the nominal 5 mm beam and the supplied Table 1 transcription in `experiments/paper_thicknesses.csv`. The default length is the printed 9100 mm working assumption. The alternative 910 mm length remains unconfirmed.

Use `--include-synthetic` to also show the separate diagnostic profile with element 3 at 7 mm and all other elements at 5 mm.

To compare a different profile, supply a one-column CSV with one positive thickness in mm per element, in beam order. Relative paths are resolved from the repository root.

```powershell
python experiments/compare_thickness.py --thicknesses path/to/profile.csv --length 910
```

The number of CSV rows determines the number of elements. `--modes` sets the number of bending frequencies to display. Verify any paper-specific thickness corrections against the original reference before using them.

## Clean receptance FRFs

Run `python experiments/generate_receptance_data.py` from the repository root. The default sweep is 0–1000 Hz in 1 Hz steps, with a transverse unit force at node 11. The spacing and excitation location are provisional implementation choices. Use `--help` for grid, excitation and diagnostic options.

The generator writes nominal and modified columns and metadata separately under `results/receptance_9100mm/` and `results/receptance_910mm/`. It retains all 87 free responses and the 29-node and 15-node response subsets. No damping or noise is added.

The solver scales dynamic stiffness by congruence with `D = diag(K)^(-1/2)` and estimates the reciprocal 1-norm condition number of `D Z D` using LU factors. It also checks relative distance to the generalized eigenvalues. The default rejection thresholds are `1e-12` for reciprocal conditioning and `1e-8` for relative spectral distance. These are numerical choices. Conditioning depends on coordinate scaling, particularly when translations and rotations are mixed, and is not a physical error bound. Rejected rows contain NaN and have a false validity mask. A finite grid can miss resonances between samples.

Receptance is signed. Translation responses to a force have units mm/N and rotation responses have units rad/N. If a rotational excitation is selected, the input is a moment in N mm.

## Planned stages

1. Review the paper and record model assumptions and data provenance.
2. Implement and validate the beam finite element model and modal analysis. The uniform baseline is in place.
3. Add comparison metrics and tests using documented reference cases.
4. Implement and validate IESM and RFM separately against the reference.
5. Run documented studies and prepare figures and the research report.

Keep generated outputs in `results/` and avoid committing virtual environments, caches, and large Abaqus databases.

## Research documentation

The [Day 01 research log](research_log/2026-12-21_day-01.md) records study progress, concepts understood, and practical work remaining. Daily entries live in `research_log/`.

The [FEM baseline notes](research_log/fem_baseline.md) record the Section 4 study, length comparison, and validation limits.

The [FEM milestone](research_log/2026-12-22_fixed_fixed_fem.md), [variable-thickness milestone](research_log/2026-12-25_variable_thickness.md) and [Stage 3/3.5 report](research_log/2026-12-26_stage-03_and_03-5.md) document the subsequent work. The first two dates are commit-date anchors. The Stage 2 and Stage 3 work dates remain unconfirmed.

Use `references/study_notes/` for original study notes and `references/papers/` for reference papers. Preserve original documents and check that any files committed to this public repository may be shared.
