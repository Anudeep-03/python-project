import json
import os
from typing import List
from .models import Expense

class JSONStorage:
    """
    Handles persistence of expenses using a JSON file.
    """
    def __init__(self, filepath: str = "data/expenses.json"):
        self.filepath = filepath
        self._ensure_directory_exists()

    def _ensure_directory_exists(self):
        """Ensures the directory for the storage file exists."""
        dir_name = os.path.dirname(self.filepath)
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name)

    def load_expenses(self) -> List[Expense]:
        """Reads and deserializes expenses from the JSON file."""
        if not os.path.exists(self.filepath):
            return []

        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Expense.from_dict(item) for item in data]
        except (json.JSONDecodeError, IOError):
            print(f"Error reading {self.filepath}. Returning empty list.")
            return []

    def save_expenses(self, expenses: List[Expense]):
        """Serializes and writes a list of expenses to the JSON file."""
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                data = [expense.to_dict() for expense in expenses]
                json.dump(data, f, indent=4)
        except IOError as e:
            print(f"Error saving to {self.filepath}: {e}")
