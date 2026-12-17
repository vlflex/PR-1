import pytest

from calculator import add, divide, power


def test_add_returns_sum() -> None:
    assert add(2, 3) == 5


def test_add_supports_negative_and_fractional_values() -> None:
    assert add(-2.5, 1.5) == -1.0


def test_divide_returns_quotient() -> None:
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5


def test_divide_by_zero_raises_value_error() -> None:
    with pytest.raises(ValueError, match="division by zero"):
        divide(10, 0)


def test_power_returns_exponentiation_result() -> None:
    assert power(2, 3) == 8
    assert power(4, 0.5) == 2