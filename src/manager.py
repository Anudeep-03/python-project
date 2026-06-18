from typing import List
from .models import Expense
from .storage import JSONStorage

class ExpenseManager:
    """
    Service layer for managing expenses.
    """
    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def add_expense(self, date: str, category: str, amount: float, description: str):
        """Adds a new expense and persists it to storage."""
        expenses = self.storage.load_expenses()
        new_expense = Expense(date=date, category=category, amount=amount, description=description)
        expenses.append(new_expense)
        self.storage.save_expenses(expenses)
        return new_expense

    def get_all_expenses(self) -> List[Expense]:
        """Retrieves all recorded expenses."""
        return self.storage.load_expenses()

    def calculate_total(self) -> float:
        """Calculates the total sum of all expense amounts."""
        expenses = self.get_all_expenses()
        return sum(expense.amount for expense in expenses)
