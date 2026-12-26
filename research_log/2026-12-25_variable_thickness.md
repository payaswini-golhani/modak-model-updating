# 25 December 2026 — Variable-thickness beam and paper profile

## 1. Objective

Extend the validated uniform beam to element-wise thickness and compare the nominal profile with the Table 1 transcription.

The profile commit is dated 25 December. The exact work date is unconfirmed. This entry uses the commit date as its anchor.

## 2. Work completed

Added variable-thickness assembly, separate nominal and paper-profile CSVs, a comparison experiment and tests. Updated the reproduction log and README. The experiment supports both length interpretations and an optional synthetic diagnostic profile.

## 3. Files created or modified

- `src/fe_beam.py` gained `assemble_variable_thickness_matrices`.
- `experiments/nominal_thicknesses.csv` and `experiments/paper_thicknesses.csv` contain separate 30-element profiles.
- `experiments/compare_thickness.py` loads and validates profiles and compares bending frequencies.
- `tests/test_variable_thickness.py` was added and `tests/test_fe_beam.py` was adjusted.
- `README.md` and `report/reproduction_log.md` document the setup and interpretation.

## 4. Methodology

For each rectangular element, use area `A = b h` and second moment `I = b h³ / 12`. Assemble its stiffness and mass contributions using that element's thickness. The nominal profile is 5 mm throughout.

The Table 1 deviations are interpreted as relative increases over 5 mm. Elements 3, 5, 11, 16, 25 and 29 become 6.0, 7.0, 6.25, 7.0, 6.5 and 6.5 mm respectively. All other elements become 5.5 mm. The optional synthetic profile is a separate diagnostic.

## 5. Validation and numerical results

Tests cover uniform-profile equivalence, element-wise assembly, changes to matrices and frequencies, invalid profiles and CSV input. The current comparison command produced these first seven bending frequencies.

| Mode | 9100 nominal (Hz) | 9100 modified (Hz) | 910 nominal (Hz) | 910 modified (Hz) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.31428 | 0.35528 | 31.42783 | 35.52773 |
| 2 | 0.86632 | 0.96561 | 86.63226 | 96.56062 |
| 3 | 1.69835 | 1.90433 | 169.83545 | 190.43317 |
| 4 | 2.80753 | 3.14598 | 280.75267 | 314.59847 |
| 5 | 4.19414 | 4.73353 | 419.41356 | 473.35301 |
| 6 | 5.85834 | 6.49498 | 585.83438 | 649.49751 |
| 7 | 7.80045 | 8.76196 | 780.04493 | 876.19578 |

These values are from the current experiment, rerun during documentation reconstruction. They are not claimed as original-day output.

## 6. Problems and discrepancies

The modified and nominal frequencies differ in the current run. The length discrepancy remains unresolved. A uniform input would reproduce the nominal profile and cannot demonstrate a thickness effect.

## 7. Open research questions

- Does the paper's numerical output support either length interpretation?
- Are the assumed element labels and discretisation consistent with the reference?
- What modal and response data are needed for later updating?

## 8. Assumptions and limitations

The deviations are applied relative to the nominal thickness, with constant thickness per element and uniform element length. The 910 mm case remains unconfirmed. No updating algorithms are implemented by this milestone.

## 9. Next steps

Generate clean modal data with explicit coordinate mappings and numerical conventions. Preserve the full eigenvectors and separate the two length cases.

## 10. References and supporting evidence

- Git commit `1c4550b`, dated 25 December 2026.
- [Reproduction log](../report/reproduction_log.md), Table 1 profile interpretation.
- [Modak et al. (2002)](https://doi.org/10.1016/S0045-7949(02)00017-2), Table 1.
- Run `python experiments/compare_thickness.py --length 9100` or use `--length 910`.
