from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with properties: ID, description, completion status, and creation timestamp
    """
    id: int
    title: str
    description: Optional[str] = None
    status: str = "pending"  # Either "pending" or "completed"
    created_at: datetime = None

    def __post_init__(self):
        """
        Initialize the Task object, setting the creation timestamp if not provided
        and validating the status and title.
        """
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.status not in ["pending", "completed"]:
            raise ValueError("Status must be either 'pending' or 'completed'")
        if not self.title or len(self.title.strip()) == 0:
            raise ValueError("Title is required and cannot be empty")