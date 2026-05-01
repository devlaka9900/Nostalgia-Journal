# Import json for serialization.
import json
# Import os for existence checks.
import os
# Import List for type hints.
from typing import List
# Import the entry model.
from app.models.entry import JournalEntry


# Persist journal entries in a local JSON file.
class JsonJournalRepository:
    # Initialize the repository with a data file path.
    def __init__(self, file_path: str):
        # Store the file path.
        self.file_path = file_path

    # Load all entries from disk.
    def load_all(self) -> List[JournalEntry]:
        # Return an empty list when the file does not exist.
        if not os.path.exists(self.file_path):
            return []

        try:
            # Open the JSON file for reading.
            with open(self.file_path, "r", encoding="utf-8") as file:
                # Read the raw payload.
                data = json.load(file)
        except json.JSONDecodeError as error:
            # Raise a readable error for corrupted files.
            raise ValueError("The journal data file is corrupted.") from error
        except Exception as error:
            # Raise a readable error for general load failures.
            raise RuntimeError(f"Failed to load journal entries: {error}") from error

        # Return entry models converted from raw dictionaries.
        return [JournalEntry.from_dict(item) for item in data]

    # Save all entries to disk.
    def save_all(self, entries: List[JournalEntry]) -> None:
        try:
            # Get the parent folder for the JSON file.
            directory = os.path.dirname(self.file_path)
            # Create the parent folder when it does not exist.
            if directory:
                os.makedirs(directory, exist_ok=True)

            # Open the JSON file for writing.
            with open(self.file_path, "w", encoding="utf-8") as file:
                # Write the entries in pretty JSON format.
                json.dump([entry.to_dict() for entry in entries], file, indent=4, ensure_ascii=False)
        except Exception as error:
            # Raise a readable error for save failures.
            raise RuntimeError(f"Failed to save journal entries: {error}") from error