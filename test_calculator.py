import pytest
from calculator import add, subtract, multiply, divide

def test_add_positive():
    assert add(2, 3) == 5

def test_subtract_positive():
    assert subtract(5, 3) == 2

def test_multiply_positive():
    assert multiply(2, 3) == 6

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)