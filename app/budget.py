from app.config import DEFAULT_BUDGET


class Budget:
    """
    Handles budget calculations.
    """

    def __init__(self, budget=DEFAULT_BUDGET):
        self.budget = budget

    def total_spent(self, expenses):
        """
        Calculate total amount spent.
        """
        return sum(expense["amount"] for expense in expenses)

    def remaining_budget(self, expenses):
        """
        Calculate remaining budget.
        """
        return self.budget - self.total_spent(expenses)

    def is_budget_exceeded(self, expenses):
        """
        Check if spending exceeds the budget.
        """
        return self.total_spent(expenses) > self.budget

    def set_budget(self, new_budget):
        """
        Update the budget.
        """
        self.budget = new_budget