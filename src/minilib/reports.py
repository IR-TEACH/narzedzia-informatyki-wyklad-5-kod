"""Raport terminów: komu wysłać przypomnienie i ile wynosi kara."""

import json
from datetime import date, datetime

from minilib.fines import calculate_fine


def load_loans(path="data/loans.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def overdue_report(loans, library, now=None):
    """Wypożyczenia, których termin minął albo mija dziś."""
    now = now or datetime.now()
    lines = [f"Raport z {now:%Y-%m-%d %H:%M:%S}"]
    for loan in loans:
        days_late = (now.date() - date.fromisoformat(loan["due"])).days
        if days_late >= 0:
            book = library.find_by_isbn(loan["isbn"])
            fine = calculate_fine(days_late)
            lines.append(f"{loan['email']}: {book.title}, {days_late} dni, {fine} zł")
    return lines
