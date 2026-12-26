# Through 26 December 2026 — Modak et al. reproduction record

## 1. Objective

Reproduce the structural model-updating study of Modak et al. (2002) using a validated beam FEM model and clean simulated modal and receptance data. Keep the reference facts distinct from working interpretations.

## 2. Work completed

- Recorded the fixed–fixed steel beam properties and Table 1 thickness corrections.
- Implemented the uniform and variable-thickness beam FEM, modal extraction and measurement selection.
- Generated separate clean modal datasets for nominal and modified beams at 9100 mm and 910 mm.
- Generated undamped receptance columns and audited their numerical consistency. The frequency-resolution study remains open.

The reference properties are width 50 mm, thickness 5 mm, Young's modulus 2.0 × 10¹¹ N/m² and density 7800 kg/m³. The paper prints 9100 mm for length.

## 3. Files created or modified

- `src/fe_beam.py` contains beam matrices, assembly, boundary conditions and eigenvalue analysis.
- `src/modal_data.py` and `experiments/generate_simulated_data.py` extract and export modal data.
- `src/frf.py` and `experiments/generate_receptance_data.py` generate clean receptance columns.
- `experiments/nominal_thicknesses.csv` and `experiments/paper_thicknesses.csv` preserve separate profiles.
- `research_log/` contains dated progress and baseline notes.
- `results/` contains local generated datasets and audit outputs, which are ignored by Git.

## 4. Methodology

The working interpretation uses 30 two-node Euler–Bernoulli elements, 31 nodes and three DOFs per node. Fixing both ends reduces 93 global DOFs to 87 free DOFs. The material inputs are 200,000 N/mm² and 7.8 × 10⁻⁹ tonne/mm³.

Table 1 deviations are interpreted as relative increases over the nominal 5 mm thickness. Element numbers are one-based.

| Element | Reported deviation | Implemented thickness (mm) |
| --- | ---: | ---: |
| 3 | +20% | 6.0 |
| 5 | +40% | 7.0 |
| 11 | +25% | 6.25 |
| 16 | +40% | 7.0 |
| 25 | +30% | 6.5 |
| 29 | +30% | 6.5 |
| All others | +10% | 5.5 |

The modal generator retains all 93 eigenvector components, including constrained zeros, and extracts transverse responses and measurement subsets. SciPy mass normalisation is the numerical convention. Raw signs are retained. Sign alignment is available for already paired modes and does not perform mode matching.

For receptance, solve `[K − (2πf)² M] q = e_j` using reduced matrices. The provisional node 11 transverse excitation and 1 Hz grid from 0 to 1000 Hz are implementation choices. The paper describes complete data and 29- and 15-node transverse measurements. The 15-node set is 3, 5, 7, 9, 11, 13, 15, 16, 17, 19, 21, 23, 25, 27 and 29.

## 5. Validation and numerical results

The first seven uniform-beam FEM bending frequencies agree with analytical values within 0.03% under the working assumptions.

| Bending mode | Analytical 9100 mm (Hz) | Analytical 910 mm (Hz) |
| ---: | ---: | ---: |
| 1 | 0.31428 | 31.42782 |
| 2 | 0.86632 | 86.63198 |
| 3 | 1.69833 | 169.83332 |
| 4 | 2.80743 | 280.74311 |
| 5 | 4.19382 | 419.38177 |
| 6 | 5.85748 | 585.74809 |
| 7 | 7.79842 | 779.84214 |

The Stage 2 suite passed 34 tests. Modal dimensions and coordinate mappings were checked. Stage 3.5 found all 4004 saved frequency solves valid. Maximum scaled relative force residuals ranged from 5.27e-13 to 4.52e-11, and sampled reciprocity errors were at most 4.19e-12. These checks establish numerical consistency at sampled points only.

## 6. Problems and discrepancies

The printed 9100 mm length produces many more bending poles in 0–1000 Hz than the seven-mode range described in the paper. The 910 mm diagnostic alternative gives seven. Neither observation establishes a corrected geometry.

The 1 Hz grid misses or merges low-frequency peaks for the long model. Undamped poles do not have finite resonance amplitudes. The audit's sampled-peak matching is heuristic.

## 7. Open research questions

- Which length and discretisation reproduce the paper's numerical results?
- Which excitation coordinate and frequency spacing did the authors use?
- What grid refinement and mesh convergence are needed for the intended comparisons?
- How will incomplete and noisy data affect each updating method once implemented?

## 8. Assumptions and limitations

The 30-element mesh and 910 mm alternative are working interpretations. The paper does not specify the exact excitation column or spacing in the inspected text. Zero damping and no added noise apply to this clean stage. Conditioning estimates depend on coordinate scaling. No IESM or RFM implementation has been validated.

## 9. Next steps

1. Compare 1 Hz, 0.1 Hz and explicitly defined pole-aware grids with identical matrices and excitation.
2. Preserve both length cases and existing datasets. Check the paper's numerical results, geometry and measurement definitions.
3. Review resolution and mesh convergence before implementing IESM and RFM separately.

## 10. References and supporting evidence

- S. V. Modak, T. K. Kundra and B. C. Nakra (2002), *Comparative study of model updating methods using simulated experimental data*, Computers & Structures, 80(5–6), 437–447. [DOI](https://doi.org/10.1016/S0045-7949(02)00017-2).
- [Day 01](../research_log/2026-12-21_day-01.md), [FEM baseline](../research_log/fem_baseline.md) and [Stage 3/3.5 daily report](../research_log/2026-12-26_stage-03_and_03-5.md).
- [Fixed–fixed FEM](../research_log/2026-12-22_fixed_fixed_fem.md) and [variable thickness](../research_log/2026-12-25_variable_thickness.md) use commit dates as anchors. The Stage 2 and Stage 3 files are uncommitted, so their work dates remain unconfirmed.
- Local `results/frf_validation/` contains the audit report, metrics, peak table and plots. These generated outputs are Git-ignored.
- Run `python experiments/generate_simulated_data.py` for modal data. Run `python experiments/generate_receptance_data.py --help` for FRF options. Use a separate output directory to preserve existing FRFs.
