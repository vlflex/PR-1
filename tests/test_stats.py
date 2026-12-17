from stats import mean


def test_mean_returns_average_for_integers() -> None:
    assert mean([2, 4, 6]) == 4


def test_mean_returns_average_for_fractional_values() -> None:
    assert mean([1.5, 2.5]) == 2.0