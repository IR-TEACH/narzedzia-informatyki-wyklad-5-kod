"""HTTP API MiniLib. Start: uv run uvicorn minilib.api:app --reload"""

import os
from decimal import Decimal

from fastapi import FastAPI, HTTPException

from minilib.auth import CurrentMember
from minilib.book import Book
from minilib.fines import calculate_fine
from minilib.library import Library, LoanError
from minilib.reports import load_loans, overdue_report

app = FastAPI(title="MiniLib")
library = Library.from_file(os.environ.get("MINILIB_BOOKS", "data/books.json"))


@app.get("/books/{isbn}")
def get_book(isbn: str) -> Book:
    book = library.find_by_isbn(isbn)
    if book is None:
        raise HTTPException(404, "Nie ma takiej książki")
    return book


@app.post("/loans/{isbn}")
def borrow(isbn: str, member: CurrentMember) -> list[str]:
    try:
        library.borrow(member, isbn)
    except LoanError as e:
        raise HTTPException(409, str(e)) from e
    return library.loans[member.email]


@app.get("/members/{email}/loans")
def member_loans(email: str, member: CurrentMember) -> list[str]:
    if email != member.email:
        raise HTTPException(403, "To nie Twoje wypożyczenia")
    return library.loans.get(email, [])


@app.get("/reports/overdue")
def report_overdue() -> list[str]:
    return overdue_report(load_loans(), library)


@app.get("/fines/{days_late}")
def fine(days_late: int) -> Decimal:
    return calculate_fine(days_late)
