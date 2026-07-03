import json
import os

from app.config import EXPENSE_FILE
from app.logger import logger


def load_expenses():
    """
    Load all expenses from the JSON file.
    """
    if not os.path.exists(EXPENSE_FILE):
        return []

    with open(EXPENSE_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_expenses(expenses):
    """
    Save the list of expenses to the JSON file.
    """
    with open(EXPENSE_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

    logger.info("Expenses saved successfully.")