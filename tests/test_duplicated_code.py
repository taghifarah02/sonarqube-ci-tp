
import pytest
from src.duplicated_code import summarize_sales, summarize_purchases


@pytest.mark.parametrize("data, expected", [
    ([100, 200, 300], {"count": 3, "total": 600, "average": 200}),
    ([50, 100], {"count": 2, "total": 150, "average": 75}),
    ([25], {"count": 1, "total": 25, "average": 25}),
    ([], {"count": 0, "total": 0, "average": 0}),
])
def test_summarize_sales(data, expected):
    assert summarize_sales(data) == expected


@pytest.mark.parametrize("data, expected", [
    ([100, 200, 300], {"count": 3, "total": 600, "average": 200}),
    ([50, 100], {"count": 2, "total": 150, "average": 75}),
    ([25], {"count": 1, "total": 25, "average": 25}),
    ([], {"count": 0, "total": 0, "average": 0}),
])
def test_summarize_purchases(data, expected):
    assert summarize_purchases(data) == expected
