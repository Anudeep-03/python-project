from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass
class Expense:
    """
    Represents a single expense entry.
    """
    date: str
    category: str
    amount: float
    description: str

    def to_dict(self) -> Dict[str, Any]:
        """Converts the Expense instance to a dictionary for JSON serialization."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Expense':
        """Creates an Expense instance from a dictionary."""
        return cls(**data)
