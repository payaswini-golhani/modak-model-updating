# 22 December 2026 — Fixed–fixed beam FEM and analytical validation

## 1. Objective

Build a uniform Euler–Bernoulli beam model and check its bending frequencies against analytical fixed–fixed beam values.

The FEM and geometry commits are dated 22 December. The exact dates of the underlying work are unconfirmed. This entry uses the commit date as its anchor.

## 2. Work completed

Implemented element stiffness and consistent mass matrices, global assembly, fixed–fixed constraints, a generalized eigenvalue solution and analytical bending frequencies. Added a command-line demonstration and tests. Recorded the beam-length comparison in the baseline notes.

## 3. Files created or modified

- `src/fe_beam.py` gained `beam_element_matrices`, `assemble_global_matrices`, `apply_fixed_fixed_boundary_conditions`, `solve_modes`, `analytical_bending_frequencies` and `bending_frequencies`.
- `tests/test_fe_beam.py` added matrix, constraint, eigenproblem, analytical comparison and input checks.
- `research_log/fem_baseline.md` recorded the model and length comparison.
- `README.md` documented the baseline and running it.

## 4. Methodology

Each two-node element has axial displacement, transverse displacement and rotation at each node. Assemble the element matrices into global stiffness and mass matrices, then remove all three DOFs at both ends. Solve the reduced generalized eigenproblem and compare bending frequencies against the analytical fixed–fixed solution.

The working 30-element mesh has 31 nodes, 93 global DOFs and 87 free DOFs. The model uses E = 200,000 N/mm², density = 7.8 × 10⁻⁹ tonne/mm³, width 50 mm and thickness 5 mm.

## 5. Validation and numerical results

The beam demonstration returned symmetric 6 × 6 element matrices and 87 × 87 reduced matrices. For both lengths, the largest relative frequency error among the first seven analytical bending comparisons was approximately 0.02600%.

| Length | Analytical first (Hz) | Analytical seventh (Hz) | FEM first (Hz) | FEM seventh (Hz) |
| --- | ---: | ---: | ---: | ---: |
| 9100 mm | 0.31428 | 7.79842 | 0.31428 | 7.80045 |
| 910 mm | 31.42782 | 779.84214 | 31.42783 | 780.04493 |

The test file checks symmetry, rigid motions, positive element mass, boundary conditions, mass orthogonality, eigenproblem residuals and analytical agreement.

## 6. Problems and discrepancies

The reference prints 9100 mm. The 910 mm case produces frequencies 100 times higher for this uniform bending model. Analytical agreement validates the numerical formulation under these assumptions and does not resolve the printed length.

## 7. Open research questions

- Which length and discretisation match the paper's numerical results?
- How should thickness corrections be represented element by element?

## 8. Assumptions and limitations

The 30-element mesh is a working interpretation. The 910 mm case is an unconfirmed diagnostic alternative. The consistent mass formulation omits separate rotary inertia.

## 9. Next steps

Add and test element-wise thickness handling and preserve separate nominal and modified profiles. Compare the paper's numerical evidence before choosing a final geometry.

## 10. References and supporting evidence

- Git commits `f06fecf` and `0c28708`, both dated 22 December 2026.
- [FEM baseline notes](fem_baseline.md).
- [Modak et al. (2002)](https://doi.org/10.1016/S0045-7949(02)00017-2).
- Run `python src/fe_beam.py` and `python -m pytest tests/test_fe_beam.py` from the repository root.
