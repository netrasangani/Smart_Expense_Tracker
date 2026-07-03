from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.database import load_expenses, save_expenses
from app.expense import Expense
from app.budget import Budget
from app.reports import ReportGenerator

app = FastAPI(title="Smart Expense Tracker")

# Serve Static Files
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML Templates
templates = Jinja2Templates(directory="templates")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

budget = Budget()
report = ReportGenerator()


class ExpenseRequest(BaseModel):
    amount: float
    category: str
    description: str


# ---------------- HOME PAGE ---------------- #

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


# ---------------- GET ALL EXPENSES ---------------- #

@app.get("/expenses")
def get_expenses():
    return load_expenses()


# ---------------- ADD EXPENSE ---------------- #

@app.post("/expenses")
def add_expense(expense: ExpenseRequest):

    expenses = load_expenses()

    expense_id = len(expenses) + 1

    new_expense = Expense(
        expense_id,
        expense.amount,
        expense.category,
        expense.description
    )

    expenses.append(new_expense.to_dict())

    save_expenses(expenses)

    return {
        "message": "Expense Added Successfully"
    }


# ---------------- DELETE EXPENSE ---------------- #

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):

    expenses = load_expenses()

    updated_expenses = [
        expense
        for expense in expenses
        if expense["expense_id"] != expense_id
    ]

    save_expenses(updated_expenses)

    return {
        "message": "Expense Deleted Successfully"
    }


# ---------------- BUDGET ---------------- #

@app.get("/budget")
def get_budget():

    expenses = load_expenses()

    return {
        "budget": budget.budget,
        "spent": budget.total_spent(expenses),
        "remaining": budget.remaining_budget(expenses),
        "exceeded": budget.is_budget_exceeded(expenses)
    }


# ---------------- REPORT ---------------- #

@app.get("/reports")
def get_report():

    expenses = load_expenses()

    return {
        "total": report.total_expenses(expenses),
        "category_summary": report.category_summary(expenses),
        "highest_expense": report.highest_expense(expenses)
    }