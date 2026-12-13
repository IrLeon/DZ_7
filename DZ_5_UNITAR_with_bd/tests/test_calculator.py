#запуск cd "cd DZ_5_UNITAR_with_bd"
#       python -m pytest tests

import pytest

from app.calculator import monthly_cost, total_cost, weekly_cost, yearly_cost
from app.config import WEEKS_IN_YEAR
from app.models import Activity


def test_weekly_cost_and_rounding():
    assert weekly_cost(50, 3) == 150
    assert weekly_cost(33.33, 2) == 67


def test_yearly_cost():
    assert yearly_cost(100, 2) == round(100 * 2 * WEEKS_IN_YEAR)


def test_monthly_cost():
    assert monthly_cost(300, 2) == round(300 * 2 * WEEKS_IN_YEAR / 12)


def test_total_cost_empty_list():
    assert total_cost([]) == {"week": 0, "month": 0, "year": 0}


def test_total_cost_multiple_activities():
    activities = [
        Activity(activity_name="садочок", lesson_price=50.0, lessons_per_week=3),
        Activity(activity_name="евріка", lesson_price=300.0, lessons_per_week=1),
    ]

    expected_week = weekly_cost(50.0, 3) + weekly_cost(300.0, 1)
    expected_month = monthly_cost(50.0, 3) + monthly_cost(300.0, 1)
    expected_year = yearly_cost(50.0, 3) + yearly_cost(300.0, 1)

    assert total_cost(activities) == {
        "week": expected_week,
        "month": expected_month,
        "year": expected_year,
    }


@pytest.mark.parametrize(
    ("price", "days", "expected_week"),
    [
        (0.0, 1, 0),
        (120.5, 2, 241),
        (75.0, 0, 0),
    ],
)
def test_weekly_cost_parametrized(price, days, expected_week):
    assert weekly_cost(price, days) == expected_week