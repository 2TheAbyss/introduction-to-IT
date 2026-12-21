import pytest

from calculations import (
    analyze_numbers,
    calculate_average,
    count_positive,
    find_max,
)


def test_calculate_average_positive():
    assert calculate_average([10, 20, 30]) == 20


def test_calculate_average_with_negative():
    assert calculate_average([-10, 0, 10]) == 0


def test_find_max_negative():
    assert find_max([-10, -5, -20]) == -5


def test_find_max_positive():
    assert find_max([3, 15, 7, 2]) == 15


def test_count_positive_mixed():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_all_positive():
    assert count_positive([2, 5, 9]) == 3


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


# новые тестики


def test_analyze_numbers_positive():
    assert analyze_numbers([10, 20, 30]) == (10, 30, 20)


def test_analyze_numbers_negative():
    assert analyze_numbers([-10, -5, -30]) == (-30, -5, -15)


def test_analyze_numbers_mixed():
    assert analyze_numbers([-10, 0, 10]) == (-10, 10, 0)


def test_analyze_numbers_single_value():
    assert analyze_numbers([7]) == (7, 7, 7)


def test_analyze_numbers_empty_list():
    with pytest.raises(ValueError):
        analyze_numbers([])
