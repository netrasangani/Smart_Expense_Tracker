from collections import defaultdict


class ReportGenerator:
    """
    Generates expense reports.
    """

    def total_expenses(self, expenses):
        """
        Return total amount spent.
        """
        return sum(expense["amount"] for expense in expenses)

    def category_summary(self, expenses):
        """
        Return total spending for each category.
        """
        summary = defaultdict(float)

        for expense in expenses:
            summary[expense["category"]] += expense["amount"]

        return dict(summary)

    def highest_expense(self, expenses):
        """
        Return the expense with the highest amount.
        """
        if not expenses:
            return None

        return max(expenses, key=lambda x: x["amount"])