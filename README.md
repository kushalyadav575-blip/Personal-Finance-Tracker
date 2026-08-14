# Transaction Manager

A simple command-line transaction manager built with Python.

## Features

- Add and remove income/expense transactions
- Find transactions by ID
- Calculate income, expenses, and balance
- Filter transactions by category or date
- Save and load data using JSON
- Automatically generate unique transaction IDs
- Handle invalid input and corrupted data
- Tested with pytest

## Project Structure

- `finance.py` — Transaction class and transaction logic
- `storage.py` — Saving and loading transactions
- `main.py` — Command-line interface
- `test_expenses.py` — pytest tests
- `expenses.json` — Stored transaction data

## Running the Project

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

Install pytest:

    pip install pytest

Run the program:

    python main.py

Run the tests:

    pytest

## What I Practiced

This project helped me practice OOP, custom exceptions, JSON and file handling, class methods, UUIDs, dates, modules, CLI programs, and pytest.