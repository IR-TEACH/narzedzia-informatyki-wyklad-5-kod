from decimal import Decimal

from minilib.fines import calculate_fine


def test_fine_per_day():
    assert calculate_fine(10) == Decimal("5.00")


def test_fine_is_capped():
    assert calculate_fine(100) == Decimal("20.00")


def test_no_fine_when_returned_on_time():
    assert calculate_fine(0) == Decimal("0.00")
