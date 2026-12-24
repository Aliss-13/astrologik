import pytest

from numerical.solvers import resolve_angular_collisions

# python -m pytest tests/test_resolve_angular_collisions.py -v

@pytest.mark.parametrize(
    "positions",
    [
        {},
        {"A": 30.0},
        {"A": 30.0, "B": 90.0},
        {"A": 30.0, "B": 45.0}
    ]
)
def test_resolve_angular_collisions_without_collision(positions):
    expected = positions.copy()
    result = resolve_angular_collisions(positions)

    assert result == expected


@pytest.mark.parametrize(
    "positions, expected",
    [
        ({"A": 30.0, "B": 34.0}, {"A": 24.5, "B": 39.5}),
        ({"A": 30.0, "B": 30.0}, {"A": 22.5, "B": 37.5}),
        ({"A": 358.0, "B": 2.0}, {"A": 352.5, "B": 7.5}),
        ({"A": 30, "B": 31, "C": 32}, {"A": 16, "B": 31, "C": 46}),
        ({"A": 30, "B": 30, "C": 30}, {"A": 15, "B": 30, "C": 45}),
        ({"A": 30, "B": 34, "C": 90}, {"A": 24.5, "B": 39.5, "C": 90})
    ]
)

def test_resolve_angular_collisions_with_collision(positions, expected):
    result = resolve_angular_collisions(positions, minimum_separation=15.0, tolerance=0.001, max_iterations=500)
    assert result == pytest.approx(expected, abs=0.001)


def test_resolve_angular_collisions_from_hell():

    positions = {
        "A": 30.0,
        "B": 30.0,
        "C": 30.0,
        "D": 30.0,
        "E": 30.0,
        "F": 30.0,
        "G": 30.0,
        "H": 30.0,
        "I": 30.0,
        "J": 30.0
    }

    result = resolve_angular_collisions(positions, minimum_separation=15.0, tolerance=0.001, max_iterations=500)

    assert result.keys() == positions.keys()

    for angle in result.values():
        assert 0 <= angle  < 360    
    
    sorted_angles = sorted(result.values())

    for index, current_angle in enumerate(sorted_angles):
        next_angle = sorted_angles[(index + 1) % len(sorted_angles)]
        distance = (next_angle - current_angle)
    
        if index == len(sorted_angles) - 1:
            distance += 360
    
        assert distance >= 15 - 0.001


def test_resolve_angular_collisions_exact_capacity():

    positions = {
        "A": 30.0,
        "B": 30.0,
        "C": 30.0,
        "D": 30.0
    }

    result = resolve_angular_collisions(positions, minimum_separation=90.0, tolerance=0.001, max_iterations=500)
    assert result == pytest.approx({"A": 255, "B": 345, "C": 75, "D": 165}, abs=0.001)


def test_resolve_angular_collisions_insufficient_capacity():

    positions = {
        "A": 30.0,
        "B": 30.0,
        "C": 30.0,
        "D": 30.0
    }

    with pytest.raises(ValueError, match="La séparation minimale est trop grande pour le nombre d'items."):
        resolve_angular_collisions(positions, minimum_separation=100.0, tolerance=0.001, max_iterations=500)



@pytest.mark.parametrize(
    "positions, invalid_item", 
    [
        ({"A": 2000, "B": 30.0, "C": 60.0, "D": 90.0}, "A"),
        ({"A": 180, "B": 30.0, "C": -15}, "C"),
        ({"A": 180, "B": float("-inf"), "C": 80}, "B"),
        ({"A": 180, "B": 100, "D": float("nan")}, "D"),
        ({"A": 180, "B": 100, "F": 360}, "F"),
        ({"A": float("inf"), "B": 20, "C": 80}, "A")
    ]
)

def test_resolve_angular_collisions_invalid_angle(positions, invalid_item):

    with pytest.raises(ValueError, match=f"L'angle associé à {invalid_item} doit être fini et compris entre 0° inclus et 360° exclu."):
        resolve_angular_collisions(positions)



@pytest.mark.parametrize(
    "invalid_minimum_separation", 
    [0, -15, float("-inf"), float("nan"), float("inf")]
)

def test_resolve_angular_collisions_invalid_minimum_separation(invalid_minimum_separation):
    
    positions = {
        "A": 30.0,
        "B": 80.0,
        "C": 300.0,
        "D": 3.0
    }

    with pytest.raises(ValueError, match="La séparation minimale choisie n'est pas un nombre valide."):
        resolve_angular_collisions(positions, minimum_separation=invalid_minimum_separation, tolerance=0.001, max_iterations=500)


@pytest.mark.parametrize(
    "invalid_tolerance", 
    [15, -15, 20, float("-inf"), float("nan"), float("inf")]
)

def test_resolve_angular_collisions_invalid_tolerance(invalid_tolerance):
    
    positions = {
        "A": 30.0,
        "B": 80.0,
        "C": 300.0,
        "D": 3.0
    }

    with pytest.raises(ValueError, match="La tolérance doit être finie, positive ou nulle et strictement inférieure à la séparation minimale."):
        resolve_angular_collisions(positions, minimum_separation=15, tolerance=invalid_tolerance, max_iterations=500)


@pytest.mark.parametrize(
    "invalid_max_iterations", 
    [0, -15, 2.5, float("-inf"), float("nan"), float("inf"), "prout", True, False, 2.0]
)

def test_resolve_angular_collisions_invalid_max_iterations(invalid_max_iterations):
    
    positions = {
        "A": 30.0,
        "B": 80.0,
        "C": 300.0,
        "D": 3.0
    }

    with pytest.raises(ValueError, match="Le nombre d'itérations maximum doit être un entier strictement positif."):
        resolve_angular_collisions(positions, minimum_separation=15, tolerance=0.001, max_iterations=invalid_max_iterations)


def test_resolve_angular_collisions_not_enough_iterations():

    positions = {
        "A": 30.0,
        "B": 30.0,
        "C": 30.0,
        "D": 30.0,
        "E": 30.0,
        "F": 30.0,
        "G": 30.0,
        "H": 30.0,
        "I": 30.0,
        "J": 30.0
    }

    with pytest.raises(RuntimeError, match="Impossible de résoudre les collisions dans le nombre d'itérations autorisé."):
        resolve_angular_collisions(positions, minimum_separation=15, tolerance=0.001, max_iterations=10)


def test_resolve_angular_collisions_success_at_last_iteration():

    positions = {"A": 30.0, "B": 34.0}
    expected = {"A": 24.5, "B": 39.5}

    result = resolve_angular_collisions(positions, minimum_separation=15.0, tolerance=0.001, max_iterations=1)
    assert result == expected



@pytest.mark.parametrize(
    "tolerance, expected", 
    [
        (0.001, {"A": 30.0, "B": 44.9995}),
        (0.0001, {"A": 29.99975, "B": 44.99975}),
        (0.0, {"A": 29.99975, "B": 44.99975}),
        
    ]
)

def test_resolve_angular_collisions_tolerance(tolerance, expected):

    positions = {"A": 30.0, "B": 44.9995}

    result = resolve_angular_collisions(positions, minimum_separation=15.0, tolerance=tolerance, max_iterations=500)
    assert result == pytest.approx(expected, rel=0, abs=1e-9)



@pytest.mark.parametrize(
    "positions, expected", 
    [
        ({}, {}),
        ({"A": 30.0}, {"A": 30.0}),
        ({"A": 30.0, "B": 90.0}, {"A": 30.0, "B": 90.0}),
        ({"A": 30.0, "B": 34.0}, {"A": 24.5, "B": 39.5})
        
    ]
)

def test_resolve_angular_collisions_preserves_input(positions, expected):

    original_positions = positions.copy()

    result = resolve_angular_collisions(positions, minimum_separation=15.0, tolerance=0.001, max_iterations=500)

    assert result == expected # Le résultat est correct.
    assert original_positions == positions # Les données initiales sont préservées.
    assert result is not positions # Le résultat est un nouvel objet en mémoire.