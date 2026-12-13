
import pytest
from src.duplicated_code import summarize_sales, summarize_purchases


@pytest.mark.parametrize(
    "values, expected_count, expected_total, expected_average",
    [
        ([100, 200, 300], 3, 600, 200),
        ([50, 150], 2, 200, 100),
        ([], 0, 0, 0),
    ],
)
def test_summarize_sales(values, expected_count, expected_total, expected_average):
    result = summarize_sales(values)

    assert result["count"] == expected_count
    assert result["total"] == expected_total
    assert result["average"] == expected_average


@pytest.mark.parametrize(
    "values, expected_count, expected_total, expected_average",
    [
        ([100, 200, 300], 3, 600, 200),
        ([50, 150], 2, 200, 100),
        ([], 0, 0, 0),
    ],
)
def test_summarize_purchases(values, expected_count, expected_total, expected_average):
    result = summarize_purchases(values)

    assert result["count"] == expected_count
    assert result["total"] == expected_total
    assert result["average"] == expected_average


def test_sales_additional_metrics():
    result = summarize_sales([10, -5, 0, 15])

    assert result["minimum"] == -5
    assert result["maximum"] == 15
    assert result["positive"] == 2
    assert result["negative"] == 1
    assert result["zero"] == 1
    assert result["double_total"] == 40
    assert result["half_total"] == 10
    assert result["has_data"] is True
    assert result["average_positive"] == 12.5


def test_purchases_additional_metrics():
    result = summarize_purchases([20, -10, 0, 30])

    assert result["minimum"] == -10
    assert result["maximum"] == 30
    assert result["positive"] == 2
    assert result["negative"] == 1
    assert result["zero"] == 1
    assert result["double_total"] == 80
    assert result["half_total"] == 20
    assert result["has_data"] is True
    assert result["average_positive"] == 25


def test_empty_sales():
    result = summarize_sales([])

    assert result["minimum"] == 0
    assert result["maximum"] == 0
    assert result["has_data"] is False
    assert result["average_positive"] == 0


def test_empty_purchases():
    result = summarize_purchases([])

    assert result["minimum"] == 0
    assert result["maximum"] == 0
    assert result["has_data"] is False
    assert result["average_positive"] == 0
