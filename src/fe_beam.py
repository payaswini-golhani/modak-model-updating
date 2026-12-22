"""Straight, uniform 2D Euler–Bernoulli beam in N–mm–s units.

Each node has axial displacement, transverse displacement, and rotation.
The consistent mass matrix omits separate rotary inertia.
"""

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq


def beam_element_matrices(E, rho, A, I, Le):
    """
    DOF order:
    [u1, v1, theta1, u2, v2, theta2]

    Units:
    E   : N/mm^2
    rho : tonne/mm^3
    A   : mm^2
    I   : mm^4
    Le  : mm

    Returns:
    Ke : 6x6 element stiffness matrix in mixed translational/rotational DOFs
    Me : 6x6 consistent mass matrix in the same DOF order
    """

    if not all(np.isfinite(x) and x > 0 for x in (E, rho, A, I, Le)):
        raise ValueError("E, rho, A, I, and Le must be finite and positive")

    # 1. Axial stiffness matrix
    Ka = (E * A / Le) * np.array([
        [1, -1],
        [-1, 1]
    ])

    # 2. Bending stiffness matrix
    Kb = (E * I / Le**3) * np.array([
        [12,       6*Le,   -12,       6*Le],
        [6*Le,  4*Le**2, -6*Le,    2*Le**2],
        [-12,     -6*Le,    12,      -6*Le],
        [6*Le,  2*Le**2, -6*Le,    4*Le**2]
    ])

    # 3. Axial consistent mass matrix
    Ma = (rho * A * Le / 6) * np.array([
        [2, 1],
        [1, 2]
    ])

    # 4. Bending consistent mass matrix
    Mb = (rho * A * Le / 420) * np.array([
        [156,       22*Le,  54,       -13*Le],
        [22*Le,  4*Le**2,  13*Le,    -3*Le**2],
        [54,        13*Le, 156,       -22*Le],
        [-13*Le, -3*Le**2, -22*Le,    4*Le**2]
    ])

    # 5. Assemble axial and bending contributions
    Ke = np.zeros((6, 6))
    Me = np.zeros((6, 6))

    axial_dofs = [0, 3]
    bending_dofs = [1, 2, 4, 5]

    Ke[np.ix_(axial_dofs, axial_dofs)] += Ka
    Ke[np.ix_(bending_dofs, bending_dofs)] += Kb

    Me[np.ix_(axial_dofs, axial_dofs)] += Ma
    Me[np.ix_(bending_dofs, bending_dofs)] += Mb

    return Ke, Me


def assemble_global_matrices(E, rho, A, I, L, n_elements):
    """Assemble a uniform straight beam with three DOFs per node."""
    if not isinstance(n_elements, (int, np.integer)) or n_elements < 1:
        raise ValueError("n_elements must be a positive integer")
    Ke, Me = beam_element_matrices(E, rho, A, I, L / n_elements)
    n_dof = 3 * (n_elements + 1)
    K = np.zeros((n_dof, n_dof))
    M = np.zeros_like(K)
    for e in range(n_elements):
        dofs = np.arange(3 * e, 3 * e + 6)
        K[np.ix_(dofs, dofs)] += Ke
        M[np.ix_(dofs, dofs)] += Me
    return K, M


def apply_fixed_fixed_boundary_conditions(K, M):
    """Remove all three DOFs at each end and return the free DOF indices."""
    if K.ndim != 2 or K.shape != M.shape or K.shape[0] != K.shape[1]:
        raise ValueError("K and M must be square matrices of the same shape")
    n_dof = K.shape[0]
    if n_dof < 9 or n_dof % 3:
        raise ValueError("at least two elements with three DOFs per node are required")
    free = np.arange(3, n_dof - 3)
    return K[np.ix_(free, free)], M[np.ix_(free, free)], free


def solve_modes(K, M, free_dofs, n_modes=None):
    """Solve reduced K phi = lambda M phi; return Hz and full-size modes.

    Eigenvectors are mass-normalized by scipy.linalg.eigh. The input matrices
    are reduced and free_dofs maps their rows to the original global system.
    """
    free = np.asarray(free_dofs, dtype=int)
    if K.shape != M.shape or K.shape != (len(free), len(free)):
        raise ValueError("reduced matrices must match free_dofs")
    if n_modes is not None and not 1 <= n_modes <= len(free):
        raise ValueError("n_modes must be between 1 and the number of free DOFs")
    subset = None if n_modes is None else (0, n_modes - 1)
    eigenvalues, vectors = eigh(K, M, subset_by_index=subset)
    if np.any(eigenvalues <= 0):
        raise ValueError("non-positive eigenvalue in fixed beam model")
    modes = np.zeros((int(free.max()) + 4, len(eigenvalues)))
    modes[free, :] = vectors
    return np.sqrt(eigenvalues) / (2 * np.pi), modes


def analytical_bending_frequencies(E, rho, A, I, L, n_modes=7):
    """Fixed–fixed uniform Euler–Bernoulli bending frequencies in Hz."""
    if not all(np.isfinite(x) and x > 0 for x in (E, rho, A, I, L)):
        raise ValueError("beam properties must be finite and positive")
    if not isinstance(n_modes, (int, np.integer)) or n_modes < 1:
        raise ValueError("n_modes must be a positive integer")
    # cos(beta) = sech(beta), written without cosh overflow.
    def characteristic(beta):
        return np.cos(beta) - 2 * np.exp(-beta) / (1 + np.exp(-2 * beta))

    roots = np.array([
        brentq(characteristic, (n + 0.25) * np.pi, (n + 0.75) * np.pi)
        for n in range(1, n_modes + 1)
    ])
    return roots**2 * np.sqrt(E * I / (rho * A)) / (2 * np.pi * L**2)


def bending_frequencies(K, M, free_dofs, n_modes=7):
    """Extract bending-only frequencies for comparison with beam theory."""
    free = np.asarray(free_dofs)
    bending = np.flatnonzero(free % 3 != 0)
    if not 1 <= n_modes <= len(bending):
        raise ValueError("not enough free bending DOFs for requested modes")
    values = eigh(K[np.ix_(bending, bending)], M[np.ix_(bending, bending)],
                  eigvals_only=True, subset_by_index=(0, n_modes - 1))
    if np.any(values <= 0):
        raise ValueError("non-positive bending eigenvalue")
    return np.sqrt(values) / (2 * np.pi)


if __name__ == "__main__":

    # Beam properties
    E = 2.0e5               # N/mm^2
    rho = 7.8e-9            # tonne/mm^3
    b = 50                  # mm
    t = 5                   # mm

    A = b * t
    I = b * t**3 / 12

    L = 910                 # Temporary test length, mm
    n_elements = 30
    Le = L / n_elements

    Ke, Me = beam_element_matrices(E, rho, A, I, Le)

    print("Element stiffness matrix:")
    print(Ke)

    print("\nElement mass matrix:")
    print(Me)

    print("\nStiffness matrix shape:", Ke.shape)
    print("Mass matrix shape:", Me.shape)

    print("\nStiffness matrix symmetric:", np.allclose(Ke, Ke.T))
    print("Mass matrix symmetric:", np.allclose(Me, Me.T))

    for length in (9100.0, 910.0):
        K, M = assemble_global_matrices(E, rho, A, I, length, n_elements)
        Kr, Mr, free = apply_fixed_fixed_boundary_conditions(K, M)
        fem = bending_frequencies(Kr, Mr, free, 7)
        analytical = analytical_bending_frequencies(E, rho, A, I, length, 7)
        print(f"\nFixed–fixed beam, L = {length:g} mm")
        print(f"Global matrices: {K.shape}, reduced: {Kr.shape}, free DOFs: {len(free)}")
        print("Mode    FEM (Hz)    Analytical (Hz)    Error (%)")
        for i, (fem_i, exact_i) in enumerate(zip(fem, analytical), 1):
            error = 100 * (fem_i - exact_i) / exact_i
            print(f"{i:>4} {fem_i:>12.5f} {exact_i:>18.5f} {error:>12.5f}")
