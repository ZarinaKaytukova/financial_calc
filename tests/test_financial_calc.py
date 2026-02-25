import pytest

from src.financial_calc import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax,
)

def test_simple_interest_basic():
    assert calculate_simple_interest(10000, 5, 2) == 1000.0
    assert calculate_simple_interest(5000, 12, 1.5) == 900.0

def test_simple_interest_zero():
    assert calculate_simple_interest(10000, 5, 0) == 0.0
    assert calculate_simple_interest(10000, 0, 5) == 0.0
    assert calculate_simple_interest(0, 5, 3) == 0.0

def test_simple_interest_negative():
    with pytest.raises(ValueError):
        calculate_simple_interest(-1000, 5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(1000, -5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(1000, 5, -2)

def test_compound_interest_basic():
    assert round(calculate_compound_interest(10000, 6, 3), 2) == 11910.16
    assert round(calculate_compound_interest(5000, 8, 2, 4), 2) == 5858.30

def test_compound_interest_zero():
    assert calculate_compound_interest(10000, 5, 0) == 10000.0
    assert calculate_compound_interest(0, 5, 3) == 0.0

def test_compound_interest_invalid():
    with pytest.raises(ValueError):
        calculate_compound_interest(-1000, 5, 2)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, -1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, 0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, 3.5)

def test_calculate_tax_basic():
    assert calculate_tax(10000, 13) == 1300.0
    assert calculate_tax(50000, 20) == 10000.0
    assert calculate_tax(85000, 0) == 0.0
    assert calculate_tax(100000, 100) == 100000.0

def test_calculate_tax_negative_amount():
    with pytest.raises(ValueError):
        calculate_tax(-5000, 13)

def test_calculate_tax_invalid_rate():
    with pytest.raises(ValueError, match="между 0 до 100"):
        calculate_tax(10000, -5)
    with pytest.raises(ValueError, match="между 0 до 100"):
        calculate_tax(10000, 101)