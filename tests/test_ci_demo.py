
from src.ci_demo import calculate_average


def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20


def test_calculate_average_single_number():
    assert calculate_average([5]) == 5


def test_calculate_average_failure():
    assert calculate_average([10, 20]) == 100
