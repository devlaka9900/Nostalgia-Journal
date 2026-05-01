# Import the dataclass decorator for the model.
from dataclasses import dataclass
# Import the field helper for default values.
from dataclasses import field
# Import datetime to create timestamps.
from datetime import datetime
# Import Dict for typed serialization helpers.
from typing import Dict


# Represent a single journal entry.
@dataclass
class JournalEntry:
    # Store the unique entry identifier.
    entry_id: str
    # Store the topic or title of the entry.
    topic: str
    # Store the full body content.
    content: str
    # Store the readable date string.
    date: str
    # Store the readable time string.
    time: str
    # Store the ISO creation timestamp.
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    # Convert the model into a JSON-friendly dictionary.
    def to_dict(self) -> Dict[str, str]:
        # Return the serialized representation.
        return {
            "id": self.entry_id,
            "topic": self.topic,
            "content": self.content,
            "date": self.date,
            "time": self.time,
            "created_at": self.created_at,
        }

    # Create a model instance from a dictionary.
    @classmethod
    def from_dict(cls, data: Dict[str, str]) -> "JournalEntry":
        # Return a new entry object.
        return cls(
            entry_id=data.get("id", ""),
            topic=data.get("topic", "Untitled"),
            content=data.get("content", ""),
            date=data.get("date", ""),
            time=data.get("time", ""),
            created_at=data.get("created_at", datetime.now().isoformat()),
        )

    # Create a fresh journal entry from raw strings.
    @classmethod
    def create(cls, topic: str, content: str) -> "JournalEntry":
        # Capture the current datetime.
        now = datetime.now()
        # Return the new model instance.
        return cls(
            entry_id=now.strftime("%Y%m%d%H%M%S%f"),
            topic=topic.strip(),
            content=content.strip(),
            date=now.strftime("%Y-%m-%d"),
            time=now.strftime("%H:%M:%S"),
            created_at=now.isoformat(),
        )
