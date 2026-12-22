# FEM baseline and Section 4 study

## Study notes

The available [publisher excerpts](https://www.sciencedirect.com/science/article/pii/S0045794902000172) describe a fixed–fixed beam and compare updating with complete, incomplete, and noisy simulated experimental data. For complete data, the authors report convergence of both methods in roughly four to five iterations. For incomplete data, they report better performance from RFM in their study. Noise made iterations less stable for both methods.

The excerpts do not establish a specific cause for each IESM convergence failure. Limited modal information and poorly conditioned sensitivity systems are potential issues to investigate when the full formulation and case details are available. The full Section 4 tables and the reported seven-mode frequencies have not yet been verified.

## Beam implementation

The straight, uniform, undamped Euler–Bernoulli model uses two-node elements with axial displacement, transverse displacement, and rotation at each node. The consistent mass matrix omits separate rotary inertia. Both ends constrain all three DOFs. The 30-element mesh is a validation choice for this implementation.

Global assembly and a generalized symmetric eigenvalue solve are available in `src/fe_beam.py`. The bending-only comparison isolates transverse and rotational DOFs. Axial modes remain available in the full eigenvalue solve.

## Length check

The publisher's case-study excerpt prints 9,100 × 50 × 5 mm. The alternative 910 mm length is a sensitivity check only. With E = 200,000 N/mm² and density = 7.8 × 10⁻⁹ tonne/mm³, the analytical first and seventh bending frequencies are approximately 0.31428 and 7.79842 Hz for 9,100 mm, and 31.42782 and 779.84214 Hz for 910 mm. Bending frequencies scale with inverse length squared for this uniform beam.

The 30-element FEM results agree with the analytical bending frequencies to within 0.03% for the first seven modes. This validates the beam formulation for these assumptions. It does not establish which length reproduces the paper's reported frequencies. Compare with the original tables or figures before selecting a final length.

## Remaining work

- Verify the paper's frequency range, thickness discrepancies, and numerical details against the full paper.
- Reproduce the simulated experimental model and its modal properties and FRFs after verifying Table 1.
- Implement and validate IESM and RFM separately after the baseline is established.
