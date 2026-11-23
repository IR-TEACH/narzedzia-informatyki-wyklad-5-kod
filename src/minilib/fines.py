"""Kary za przetrzymanie książki."""

from decimal import Decimal

FINE_PER_DAY = Decimal("0.50")
MAX_FINE = Decimal("20.00")


def calculate_fine(days_late: int) -> Decimal:
    """0,50 zł za każdy dzień po terminie, najwyżej 20 zł. W terminie: 0 zł."""
    fine = Decimal("0.00")
    if days_late > 0:
        fine = days_late * FINE_PER_DAY
    return min(fine, MAX_FINE)
