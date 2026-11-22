from datetime import datetime

from minilib.reports import overdue_report

NOW = datetime(2026, 11, 20, 12, 0)
LOANS = [
    {
        "email": "anna.nowak@example.com",
        "isbn": "978-0-13-235088-4",
        "due": "2026-11-10",
    },
    {
        "email": "jan.kowalski@example.com",
        "isbn": "978-0-13-475759-9",
        "due": "2026-12-01",
    },
]


def test_overdue_report(library):
    lines = overdue_report(LOANS, library, now=NOW)

    assert len(lines) == 2  # nagłówek + Anna (Jan ma jeszcze czas)
