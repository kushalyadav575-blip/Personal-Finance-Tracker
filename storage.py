from finance import Transaction
import json
def save_transactions(expenses, filename = "expenses.json"):

    expenses = [exp.to_dict() for exp in expenses]
    with open(filename, "w") as file:
        json.dump(expenses, file)

def load_transactions(filename = "expenses.json"):

    try:
        with open(filename, "r", encoding="utf-8") as f:
            file_data = json.load(f)
            
        expenses = []
        for item in file_data:
            obj = Transaction.from_dict(item)
            expenses.append(obj)

        return expenses

    except FileNotFoundError:
        print("no file found ")
    except json.JSONDecodeError:
        print("failed to parse data")
    return []
    