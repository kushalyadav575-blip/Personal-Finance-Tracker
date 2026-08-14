import datetime
import pytest
from finance import Transaction, InvalidAmountError, InvalidTypeError
from storage import save_transactions, load_transactions

def test_valid_expense_creates_correctly():
    t = Transaction(100, "expense", "food", "lunch")
    assert t.amount == 100
    assert t.typetransaction == "expense"
    assert t.category == "food"
    assert t.description == "lunch"


def test_valid_income_creates_correctly():
    t = Transaction(500, "income", "salary")
    assert t.amount == 500
    assert t.typetransaction == "income"


def test_expense_type_is_case_insensitive():
    t = Transaction(50, "EXPENSE", "food")
    assert t.typetransaction == "expense"


def test_income_type_is_case_insensitive():
    t = Transaction(50, "INCOME", "salary")
    assert t.typetransaction == "income"


def test_negative_amount_raises_error():
    with pytest.raises(InvalidAmountError):
        Transaction(-50, "expense", "food")


def test_zero_amount_raises_error():
    with pytest.raises(InvalidAmountError):
        Transaction(0, "expense", "food")


def test_invalid_type_raises_error():
    with pytest.raises(InvalidTypeError):
        Transaction(50, "savings", "food")


def test_default_date_is_set_when_empty():
    t = Transaction(50, "expense", "food")
    parsed = datetime.datetime.fromisoformat(t.date)
    assert isinstance(parsed, datetime.datetime)


def test_custom_date_is_kept():
    t = Transaction(50, "expense", "food", date="2024-01-01")
    assert t.date == "2024-01-01"


def test_id_is_generated_when_none():
    t = Transaction(50, "expense", "food")
    assert t.id is not None
    assert isinstance(t.id, str)


def test_custom_id_is_kept():
    t = Transaction(50, "expense", "food", id="abc123")
    assert t.id == "abc123"


def test_two_transactions_get_different_ids():
    t1 = Transaction(50, "expense", "food")
    t2 = Transaction(50, "expense", "food")
    assert t1.id != t2.id


def test_str_for_expense():
    t = Transaction(100, "expense", "food", "lunch")
    assert "food" in str(t)
    assert "100" in str(t)


def test_str_for_income():
    t = Transaction(500, "income", "salary")
    assert "500" in str(t)


def test_to_dict_contains_all_fields():
    t = Transaction(100, "expense", "food", "lunch", date="2024-01-01", id="abc123")
    d = t.to_dict()
    assert d == {
        "amount": 100,
        "typetransaction": "expense",
        "category": "food",
        "description": "lunch",
        "date": "2024-01-01",
        "id": "abc123",
    }


def test_from_dict_rebuilds_equivalent_transaction():
    original = Transaction(100, "expense", "food", "lunch", date="2024-01-01", id="abc123")
    rebuilt = Transaction.from_dict(original.to_dict())

    assert rebuilt.amount == original.amount
    assert rebuilt.typetransaction == original.typetransaction
    assert rebuilt.category == original.category
    assert rebuilt.description == original.description
    assert rebuilt.date == original.date
    assert rebuilt.id == original.id


def test_save_and_load_round_trip(tmp_path):
    filename = tmp_path / "expenses.json"

    original = [
        Transaction(100, "expense", "food", "lunch"),
        Transaction(500, "income", "salary"),
    ]

    save_transactions(original, filename=str(filename))
    loaded = load_transactions(filename=str(filename))

    assert len(loaded) == 2
    assert loaded[0].amount == 100
    assert loaded[0].category == "food"
    assert loaded[1].typetransaction == "income"


def test_load_returns_empty_list_when_file_missing(tmp_path):
    filename = tmp_path / "does_not_exist.json"
    loaded = load_transactions(filename=str(filename))
    assert loaded == []


def test_load_returns_empty_list_on_malformed_json(tmp_path):
    filename = tmp_path / "bad.json"
    filename.write_text("{not valid json,,,")
    loaded = load_transactions(filename=str(filename))
    assert loaded == []


def test_load_returns_empty_list_on_wrong_structure(tmp_path):
    
    filename = tmp_path / "wrong_structure.json"
    filename.write_text('[{"foo": "bar"}]')
    loaded = load_transactions(filename=str(filename))
    assert loaded == []