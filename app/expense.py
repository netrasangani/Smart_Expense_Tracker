from datetime import datetime


class Expense:
    """
    Represents a single expense record.
    """

    def __init__(self, expense_id, amount, category, description, date=None):
        self.expense_id = expense_id
        self.amount = amount
        self.category = category
        self.description = description

        # Use today's date if none is provided
        if date:
            self.date = date
        else:
            self.date = datetime.now().strftime("%d-%m-%Y")

    def to_dict(self):
        """
        Convert Expense object to dictionary.
        Useful for saving into JSON.
        """
        return {
            "expense_id": self.expense_id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    def __str__(self):
        return (
            f"ID: {self.expense_id} | "
            f"{self.category} | "
            f"₹{self.amount} | "
            f"{self.description} | "
            f"{self.date}"
        )