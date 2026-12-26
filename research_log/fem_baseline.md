# Undated — FEM baseline and Section 4 study

## 1. Objective

Establish a uniform fixed–fixed beam baseline and assess how the reference study motivates later model updating.

## 2. Work completed

The beam implementation supports two-node Euler–Bernoulli elements with axial displacement, transverse displacement and rotation at each node. Both ends constrain all three DOFs. Global assembly and a generalized symmetric eigenvalue solve are available. Later work added variable thickness and clean modal datasets.

The available publisher excerpts describe convergence of both updating methods in roughly four to five iterations for complete data, better performance from RFM for incomplete data in the studied cases, and less stable iterations with noise for both methods. These observations are specific to the study.

## 3. Files created or modified

- `src/fe_beam.py` contains assembly, boundary conditions and modal analysis.
- `src/modal_data.py` and `experiments/generate_simulated_data.py` support the later Stage 2 workflow.
- `research_log/fem_baseline.md` records the baseline and reference-study notes.

## 4. Methodology

The uniform model uses width 50 mm, thickness 5 mm, area 250 mm² and second moment of area 520.8333 mm⁴. Material inputs are E = 200,000 N/mm² and density = 7.8 × 10⁻⁹ tonne/mm³. The consistent mass formulation omits separate rotary inertia. Bending-only comparisons isolate transverse and rotational DOFs; the full eigenproblem retains axial modes.

The working mesh uses 30 elements, 31 nodes, 93 global DOFs and 87 free DOFs. This mesh is an implementation interpretation.

## 5. Validation and numerical results

The first seven FEM bending frequencies agree with analytical values within 0.03% under the baseline assumptions.

| Bending mode | Analytical 9100 mm (Hz) | Analytical 910 mm (Hz) |
|---:|---:|---:|
| 1 | 0.31428 | 31.42782 |
| 2 | 0.86632 | 86.63198 |
| 3 | 1.69833 | 169.83332 |
| 4 | 2.80743 | 280.74311 |
| 5 | 4.19382 | 419.38177 |
| 6 | 5.85748 | 585.74809 |
| 7 | 7.79842 | 779.84214 |

For this uniform beam, bending frequencies scale with inverse length squared.

## 6. Problems and discrepancies

The publisher excerpt prints 9100 × 50 × 5 mm. The 910 mm alternative places the first seven bending modes much higher in frequency. Both cases are retained. Agreement with analytical frequencies validates the FEM formulation under the assumptions and does not determine the paper's intended length.

## 7. Open research questions

- Which geometry and discretisation reproduce the paper's numerical results?
- What explains individual IESM convergence failures? Limited modal information and poorly conditioned sensitivity systems are possible issues to investigate, not established causes for each case.

## 8. Assumptions and limitations

The 910 mm case is diagnostic and unconfirmed. The 30-element mesh is a working choice. These baseline notes originated from publisher excerpts and do not establish all Section 4 details.

## 9. Next steps

Compare the model against the full reference's numerical results and figures. Preserve both lengths until the discrepancy is resolved. Review the Stage 2 and Stage 3 evidence before implementing IESM and RFM separately.

## 10. References and supporting evidence

### Historical Stage 2 record

The previously published Stage 2 note recorded 34 passing tests and checked modal dimensions and coordinate mappings. It described separate nominal and modified datasets for 9100 mm and 910 mm, SciPy mass normalisation and raw eigenvector signs. No noise or FRFs were generated at that stage. Stage 2 was awaiting review at the time of that note. Later FRF work is recorded in the Stage 3/3.5 report.

- [Publisher case-study excerpt](https://www.sciencedirect.com/science/article/pii/S0045794902000172).
- [Modak et al. (2002)](https://doi.org/10.1016/S0045-7949(02)00017-2).
- [Reproduction log](../report/reproduction_log.md).
- [Stage 3 and 3.5 daily report](2026-12-26_stage-03_and_03-5.md).
