import json
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Smart Expense Tracker")


class Expense(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    date: str
    

class ExpenseCreate(BaseModel):
    title: str
    amount: float
    category: str
    date: str

expenses: list[Expense] = []
next_id = 1


DATA_FILE = "expenses_data.json"


def load_expenses():
    global expenses, next_id
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            expenses = [Expense(**item) for item in data]
            if expenses:
                next_id = max(e.id for e in expenses) + 1
    except FileNotFoundError:
        expenses = []


def save_expenses():
    with open(DATA_FILE, "w") as f:
        json.dump([e.model_dump() for e in expenses], f, indent=2)


load_expenses()


@app.get("/")
def root():
    return {"message": "Expense Tracker is running"}

@app.post("/expenses", response_model=Expense)
def add_expense(expense_data: ExpenseCreate):
    global next_id
    new_expense = Expense(
        id=next_id,
        title=expense_data.title,
        amount=expense_data.amount,
        category=expense_data.category,
        date=expense_data.date,
    )
    expenses.append(new_expense)
    next_id += 1
    save_expenses()
    return new_expense


@app.get("/expenses", response_model=list[Expense])
def get_expenses(category: str | None = None):
    if category is None:
        return expenses
    return [e for e in expenses if e.category.lower() == category.lower()]


@app.get("/expenses/total")
def get_total():
    overall_total = sum(e.amount for e in expenses)

    by_category: dict[str, float] = {}
    for e in expenses:
        by_category[e.category] = by_category.get(e.category, 0) + e.amount

    return {
        "overall_total": overall_total,
        "by_category": by_category,
    }

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    global expenses
    for e in expenses:
        if e.id == expense_id:
            expenses = [x for x in expenses if x.id != expense_id]
            save_expenses()
            return {"message": f"Expense {expense_id} deleted"}
    return {"message": f"Expense {expense_id} not found"}

