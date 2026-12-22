"""Validation of the straight, uniform beam formulation."""

import numpy as np
import pytest

from src.fe_beam import (
    analytical_bending_frequencies,
    apply_fixed_fixed_boundary_conditions,
    assemble_global_matrices,
    beam_element_matrices,
    bending_frequencies,
    solve_modes,
)


E, RHO, A, I, L = 2e5, 7.8e-9, 250.0, 50 * 5**3 / 12, 9100.0


def test_element_symmetry_and_rigid_motion():
    length = L / 30
    K, M = beam_element_matrices(E, RHO, A, I, length)
    assert K.shape == M.shape == (6, 6)
    np.testing.assert_allclose(K, K.T)
    np.testing.assert_allclose(M, M.T)
    # Axial translation, transverse translation, and rigid rotation.
    rigid = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1],
                      [1, 0, 0], [0, 1, length], [0, 0, 1]])
    np.testing.assert_allclose(K @ rigid, 0, atol=1e-7)
    assert np.linalg.eigvalsh(M).min() > 0


def test_assembly_and_constraints():
    K, M = assemble_global_matrices(E, RHO, A, I, L, 30)
    assert K.shape == M.shape == (93, 93)
    Kr, Mr, free = apply_fixed_fixed_boundary_conditions(K, M)
    assert Kr.shape == Mr.shape == (87, 87)
    np.testing.assert_array_equal(free, np.arange(3, 90))
    np.testing.assert_allclose(K, K.T)
    np.testing.assert_allclose(M, M.T)
    frequencies, modes = solve_modes(Kr, Mr, free, 7)
    assert np.all(np.diff(frequencies) > 0)
    assert modes.shape == (93, 7)
    np.testing.assert_array_equal(modes[[0, 1, 2, 90, 91, 92]], 0)
    reduced_modes = modes[free]
    np.testing.assert_allclose(reduced_modes.T @ Mr @ reduced_modes, np.eye(7), atol=1e-10)
    residual = Kr @ reduced_modes - (Mr @ reduced_modes) * (2 * np.pi * frequencies)**2
    assert np.linalg.norm(residual) / np.linalg.norm(Kr @ reduced_modes) < 1e-6


@pytest.mark.parametrize("length", [910.0, 9100.0])
def test_bending_matches_analytical(length):
    K, M = assemble_global_matrices(E, RHO, A, I, length, 30)
    Kr, Mr, free = apply_fixed_fixed_boundary_conditions(K, M)
    fem = bending_frequencies(Kr, Mr, free, 7)
    exact = analytical_bending_frequencies(E, RHO, A, I, length, 7)
    np.testing.assert_allclose(fem, exact, rtol=0.002)


def test_length_scaling():
    short = analytical_bending_frequencies(E, RHO, A, I, 910, 7)
    long = analytical_bending_frequencies(E, RHO, A, I, 9100, 7)
    np.testing.assert_allclose(short, 100 * long)


def test_invalid_inputs():
    with pytest.raises(ValueError):
        beam_element_matrices(E, RHO, A, I, 0)
    with pytest.raises(ValueError):
        assemble_global_matrices(E, RHO, A, I, L, 0)
