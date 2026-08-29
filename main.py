import finance
from storage import load_transactions, save_transactions

expenses: list[finance.Transaction] = load_transactions()

while True:
    choice: str = input("""
=== Transaction Manager ===
1. Add a transaction
2. Remove a transaction
3. Find a transaction by ID
4. Calculate total expenses
5. Calculate total income
6. Calculate balance
7. Filter by category
8. Filter by date
9. Find all transactions
10. EXIT

Enter your choice (1-10): """)

    if choice == "1":
        try:
            amount: int = int(input("enter the amount of the transaction : "))
            typetransaction: str = input("enter the type of transaction expense/income : ")
            category: str = input("enter the category this itpm belongs to : ")
            description: str = input("enter a description for this transaction : ")
            date: str = input("enter date of transaction or leave empty if want todays date")
            item_expense: finance.Transaction = finance.Transaction(amount, typetransaction, category, description, date)
            expenses.append(item_expense)
            print("expense succesfully added")
        except (finance.InvalidAmountError, ValueError):
            print("invalid input")

    elif choice == "2":
        id: str = input("enter the id of the transaction")
        for item in expenses:
            if item.id == id:
                index: int = expenses.index(item)
                del expenses[index]
                break
        else:
            print("transaction with that id not found")

    elif choice == "3":
        id = input("enter the id of the transaction : ")
        print(finance.filter_by_id(expenses, id))

    elif choice == "4":
        expense_total: dict[str, int] = finance.total_expenses(expenses)
        for x, y in expense_total.items():
            print(f"{x}:{y}")

    elif choice == "5":
        income_total: dict[str, int] = finance.total_income(expenses)
        for x, y in income_total.items():
            print(f"{x}:{y}")

    elif choice == "6":
        balance: int = 0
        for item in expenses:
            if item.typetransaction == "expense":
                balance -= item.amount
            elif item.typetransaction == "income":
                balance += item.amount
        print(f"your balance is {balance}")

    elif choice == "7":
        category = input("enter category: ")
        print(finance.filter_by_category(expenses, category))

    elif choice == "8":
        date = input("enter date: ")
        print(finance.filter_by_date(expenses, date))

    elif choice == "9":
        for item in expenses:
            print(item)
    elif choice == "10":
        print("exiting the loop")
        break
    else:
        print("invalid input")
    save_transactions(expenses)