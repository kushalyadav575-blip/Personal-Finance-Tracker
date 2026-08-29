from __future__ import annotations

import datetime
import uuid
from zoneinfo import ZoneInfo  # <-- ADD THIS LINE


class InvalidAmountError(Exception):
    pass


class InvalidTypeError(Exception):
    pass


class Transaction:
    def __init__(
        self,
        amount: int,
        typetransaction: str,
        category: str,
        description: str = "",
        date: str = "",
        id: str | None = None,
    ) -> None:

        if amount <= 0:
            raise InvalidAmountError("amount cant be negative or zero")

        if typetransaction.lower() == "expense" or typetransaction.lower() == "income":
            self.typetransaction: str = typetransaction.lower()
        else:
            raise InvalidTypeError("type can only be expense or income")

        if date == "":
            self.date: str = datetime.datetime.now(
                tz=ZoneInfo("Asia/Kolkata")
            ).isoformat()
        else:
            self.date = date

        if id is None:
            self.id: str = str(uuid.uuid4())
        else:
            self.id = id

        self.amount: int = amount
        self.category: str = category
        self.description: str = description

    def __str__(self) -> str:
        if self.typetransaction == "expense":
            return f"Expense for {self.category} cost {self.amount}({self.description})"
        elif self.typetransaction == "income":
            return f"Income of {self.amount} registered"

    def to_dict(self) -> dict:
        return {
            "amount": self.amount,
            "typetransaction": self.typetransaction,
            "category": self.category,
            "description": self.description,
            "date": self.date,
            "id": self.id,
        }

    @classmethod
    def from_dict(cls, data: dict) -> Transaction:
        return cls(
            data["amount"],
            data["typetransaction"],
            data["category"],
            data["description"],
            data["date"],
            data["id"],
        )


def filter_by_id(expenses: list[Transaction], id: str) -> list[Transaction]:
    return [item for item in expenses if item.id == id]


def total_expenses(expenses: list[Transaction]) -> dict[str, int]:
    totals: dict[str, int] = {}

    for item in expenses:
        if item.typetransaction == "expense":
            totals[item.category]=totals.get(item.category, 0) + item.amount

    return totals


def total_income(expenses: list[Transaction]) -> dict[str, int]:
    totals: dict[str, int] = {}

    for item in expenses:
        if item.typetransaction == "income":
            totals[item.category] = totals.get(item.category, 0) + item.amount

    return totals


def filter_by_category(expenses: list[Transaction], category: str) -> list[Transaction]:
    return [item for item in expenses if item.category == category]


def filter_by_date(expenses: list[Transaction], date: str) -> list[Transaction]:
    return [item for item in expenses if item.date.startswith(date)]
