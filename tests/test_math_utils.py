import pytest
from sonarpy.math_utils import add, divide, factorial, compute_stats

def test_add_basic():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_divide_normal():
    assert divide(10, 2) == 5

def test_factorial_small():
    assert factorial(0) == 1
    assert factorial(5) == 120

def test_compute_stats_ok():
    mean, mx = compute_stats([2, 4, 6, 8])
    assert mean == 5
    assert mx == 8

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)

def test_compute_stats_empty():
    with pytest.raises(ZeroDivisionError):
        compute_stats([])
