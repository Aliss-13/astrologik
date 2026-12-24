import pytest
from numerical.solvers import bisection

def residual(x):
    return x - 30


def residual_square(x):
    return x ** 2 - 25


def residual_nan(x):
    if x == 0:
        return float("nan")
    else:
        return x - 30

def residual_minus_inf(x):
    if x == 0:
        return float("-inf")
    else:
        return x - 30

def residual_inf(x):
    if x == 0:
        return float("inf")
    else:
        return x - 30


def residual_tiny_positive(x):
    return 1e-200

def residual_tiny(x):
    return (x - 30) * 1e-200

# python -m pytest tests/numerical/test_bisection.py -v

@pytest.mark.parametrize(
    "residual, a, b, max_iterations, tolerance, expected",
    [
        (residual, 0, 90, 100, 1e-6, 30),
        (residual_square, 0, 10, 100, 1e-6, 5),
        (residual_square, -10, 0, 100, 1e-6, -5),
        (residual_square, 2, 10, 100, 1e-6, 5)
    ]
)

def test_bisection(residual, a, b, max_iterations, tolerance, expected):
    result = bisection(residual, a, b, max_iterations, tolerance)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)


@pytest.mark.parametrize(
    "residual, a, b, max_iterations, tolerance, expected",
    [
        (residual, 30, 90, 100, 1e-6, 30),
        (residual, -50, 30, 100, 1e-6, 30)
    ]
)

def test_bisection_bounds(residual, a, b, max_iterations, tolerance, expected):
    result = bisection(residual, a, b, max_iterations, tolerance)
    assert result == expected


@pytest.mark.parametrize(
    "residual, a, b, max_iterations, tolerance",
    [
        (residual, 20, 20, 100, 1e-6), # Intervalle dégénéré sans racine
        (residual, -30, -10, 100, 1e-6), # Deux résidus négatifs
        (residual, 40, 60, 100, 1e-6) # Deux résidus positifs
    ]
)

def test_bisection_invalid_interval(residual, a, b, max_iterations, tolerance):
    with pytest.raises(ValueError, match="L'intervalle initial n'encadre pas une racine."):
        bisection(residual, a, b, max_iterations, tolerance)


def test_bisection_reversed_bounds():
    with pytest.raises(ValueError, match="Les bornes sont inversées."):
        bisection(residual, 120, 20, 100, 1e-6)


@pytest.mark.parametrize("tolerance", [-1e-6, 0])
def test_bisection_invalid_tolerance(tolerance):
    with pytest.raises(ValueError, match="La tolérance doit être strictement positive."):
        bisection(residual, 20, 80, 100, tolerance)


@pytest.mark.parametrize("max_iterations", ["blabla", 2.5, True, None])
def test_bisection_invalid_max_iterations_type(max_iterations):
    with pytest.raises(TypeError, match="Le maximum d'itérations doit être un entier."):
        bisection(residual, 20, 80, max_iterations, 1e-6)


@pytest.mark.parametrize("max_iterations", [-10, 0])
def test_bisection_invalid_max_iterations_value(max_iterations):
    with pytest.raises(ValueError, match="Le maximum d'itérations doit être strictement positif."):
        bisection(residual, 20, 80, max_iterations, 1e-6)


@pytest.mark.parametrize(
    "a, b, tolerance",
        [
            (float("inf"), 90, 1e-6),
            (float("-inf"), 90, 1e-6),
            (float("nan"), 90, 1e-6),
            (20, float("inf"), 1e-6),
            (20, float("-inf"), 1e-6),
            (20, float("nan"), 1e-6),
            (20, 90, float("inf")),
            (20, 90, float("-inf")),
            (20, 90, float("nan"))
        ]
    )

    # float("inf")   # Infini positif
    # float("-inf")  # Infini négatif
    # float("nan")   # Not a Number

def test_bisection_non_finite_parameters(a, b, tolerance):
    with pytest.raises(ValueError, match="Les bornes et la tolérance doivent être des nombres finis."):
        bisection(residual, a, b, 100, tolerance)


@pytest.mark.parametrize(
    "function, a, b",
        [
            (residual_nan, 0, 80),
            (residual_nan, -50, 0),
            (residual_inf, 0, 80),
            (residual_inf, -50, 0),
            (residual_minus_inf, 0, 80),
            (residual_minus_inf, -50, 0)
        ]
    )
def test_bisection_non_finite_boundary_residuals(function, a, b):
    with pytest.raises(ValueError, match="Les résidus fa et fb doivent être des nombres finis."):
        bisection(function, a, b, 100, 1e-6)


@pytest.mark.parametrize("function", [residual_nan, residual_inf, residual_minus_inf])
def test_bisection_non_finite_midpoint_residual(function):
    with pytest.raises(ValueError, match="Le résidu fm doit être un nombre fini."):
        bisection(function, -100, 100, 100, 1e-6)


def test_bisection_residual_tiny_positive():
    with pytest.raises(ValueError, match="L'intervalle initial n'encadre pas une racine."):
        bisection(residual_tiny_positive, -100, 100, 100, 1e-6)


def test_bisection_residual_tiny():
    result = bisection(residual_tiny, 0, 90, 100, 1e-6)
    assert result == pytest.approx(30, abs=1e-6, rel=0)


def test_bisection_non_convergence():
    with pytest.raises(RuntimeError, match="La dichotomie n'a pas convergé."):
        bisection(residual, 0, 90, 1, 1e-6)


def test_bisection_custom_tolerance():
    result = bisection(residual, 0, 90, 100, 10)
    assert result == 30.9375