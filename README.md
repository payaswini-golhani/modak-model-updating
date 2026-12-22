# Modak Model Updating

This repository will support a reproduction of the structural model updating study by Modak, Kundra, and Nakra (2002). The goal is to build and validate a beam finite element model, compare two updating methods, and document the effects of available modal data on the comparison.

## Reference

S. V. Modak, T. K. Kundra, and B. C. Nakra, “Comparative study of model updating methods using simulated experimental data,” *Computers & Structures*, 80(5–6), 437–447, 2002. [DOI](https://doi.org/10.1016/S0045-7949(02)00017-2).

The paper compares inverse eigensensitivity and response function methods using simulated experimental data. Paper-specific parameters, equations, and results will be documented after reviewing the reference.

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

Use `references/study_notes/` for original study notes and `references/papers/` for reference papers. Preserve original documents and check that any files committed to this public repository may be shared.
