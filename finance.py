import datetime 
import uuid

class InvalidAmountError(Exception):
    pass

class InvalidTypeError(Exception):
    pass

class Transaction:


    def __init__(self, amount, typetransaction, category, description = "", date="", id = None):

        if amount <= 0:
            raise  InvalidAmountError("amount cant be negative or zero")
        
        if typetransaction.lower() == "expense" or typetransaction.lower() == "income":
            self.typetransaction = typetransaction.lower()
        else:
            raise InvalidTypeError("type can only be expense or income")
        
        if date == "":
            self.date = datetime.datetime.today().isoformat()
        else:
            self.date = date

        if id is None:
            self.id = str(uuid.uuid4())
        else:
            self.id = id
        self.amount = amount
        self.category = category
        self.description = description

    def __str__(self):

        if self.typetransaction == "expense":
            return f"Expense for {self.category} cost {self.amount}({self.description})"
        elif self.typetransaction == "income":
            return f"Income of {self.amount} registered"

    def to_dict(self):

        return {"amount": self.amount, "typetransaction": self.typetransaction, "category": self.category, "description": self.description, "date": self.date, "id": self.id}

    @classmethod
    def from_dict(cls, data):

        return cls(data["amount"], data["typetransaction"], data["category"], data["description"], data["date"], data["id"])



def filter_by_id(expenses, id):
    return [item for item in expenses if item.id==id]

def total_expenses(expenses):
    typetransaction={}
    for item in expenses:
        if item.typetransaction == "expense":
            typetransaction[item.category] = typetransaction.get(item.category,0) + item.amount
    return typetransaction

def total_income(expenses):
    typetransaction={}
    for item in expenses:
        if item.typetransaction == "income":
            typetransaction[item.category] = typetransaction.get(item.category,0) + item.amount
    return typetransaction

def filter_by_category(expenses, category):
    return [item for item in expenses if item.category==category]

def filter_by_date(expenses, date):
    return [item for item in expenses if item.date==date]