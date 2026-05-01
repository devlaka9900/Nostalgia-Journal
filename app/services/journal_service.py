# Import Counter for metrics.
from collections import Counter
# Import typing helpers.
from typing import List
# Import the journal entry model.
from app.models.entry import JournalEntry

# Define the readable month mapping.
MONTH_MAP = {
    "01": "January",
    "02": "February",
    "03": "March",
    "04": "April",
    "05": "May",
    "06": "June",
    "07": "July",
    "08": "August",
    "09": "September",
    "10": "October",
    "11": "November",
    "12": "December",
}


# Handle journal business rules.
class JournalService:
    # Initialize the service with a repository.
    def __init__(self, repository):
        # Store the repository dependency.
        self.repository = repository
        # Create the in-memory entry list.
        self.entries: List[JournalEntry] = []

    # Load entries from persistent storage.
    def initialize(self) -> None:
        # Read all entries from the repository.
        self.entries = self.repository.load_all()
        # Keep the entries sorted after loading.
        self._sort_entries()

    # Sort entries by newest first.
    def _sort_entries(self) -> None:
        # Sort the list in place.
        self.entries.sort(key=lambda item: item.created_at, reverse=True)

    # Add a new entry.
    def add_entry(self, topic: str, content: str) -> JournalEntry:
        # Reject blank topics.
        if not topic.strip():
            raise ValueError("Please enter a topic.")
        # Reject blank content.
        if not content.strip():
            raise ValueError("Please enter your journal text.")

        # Create the new entry.
        entry = JournalEntry.create(topic=topic, content=content)
        # Append it to memory.
        self.entries.append(entry)
        # Sort the list.
        self._sort_entries()
        # Save the updated data.
        self.repository.save_all(self.entries)
        # Return the new entry.
        return entry

    # Delete an entry by id.
    def delete_entry(self, entry_id: str) -> bool:
        # Count the current number of entries.
        original_count = len(self.entries)
        # Filter out the matching entry.
        self.entries = [entry for entry in self.entries if entry.entry_id != entry_id]
        # Return False when nothing changed.
        if len(self.entries) == original_count:
            return False
        # Save the updated list.
        self.repository.save_all(self.entries)
        # Confirm the deletion.
        return True

    # Return an entry matching the given id.
    def get_entry_by_id(self, entry_id: str):
        # Search through all entries.
        for entry in self.entries:
            # Return the matching entry.
            if entry.entry_id == entry_id:
                return entry
        # Return None when there is no match.
        return None

    # Build month and year filter values.
    def get_filter_values(self):
        # Create sets for unique values.
        months = set()
        years = set()

        # Loop through all entries.
        for entry in self.entries:
            # Split the date into components.
            parts = entry.date.split("-")
            # Skip malformed dates.
            if len(parts) != 3:
                continue
            # Store the year.
            years.add(parts[0])
            # Store the readable month when possible.
            if parts[1] in MONTH_MAP:
                months.add(MONTH_MAP[parts[1]])

        # Build the ordered month values.
        month_values = ["All"] + [name for name in MONTH_MAP.values() if name in months]
        # Build the ordered year values.
        year_values = ["All"] + sorted(years, reverse=True)
        # Return both value lists.
        return month_values, year_values

    # Return filtered entries by month and year.
    def get_filtered_entries(self, month: str = "All", year: str = "All") -> List[JournalEntry]:
        # Create a result list.
        results = []

        # Loop through all entries.
        for entry in self.entries:
            # Split the date into parts.
            parts = entry.date.split("-")
            # Skip malformed dates.
            if len(parts) != 3:
                continue
            # Extract the year.
            entry_year = parts[0]
            # Extract the month number.
            entry_month_number = parts[1]
            # Convert the month number into a name.
            entry_month_name = MONTH_MAP.get(entry_month_number, "")
            # Check the month filter.
            month_match = month == "All" or entry_month_name == month
            # Check the year filter.
            year_match = year == "All" or entry_year == year
            # Append the entry when both match.
            if month_match and year_match:
                results.append(entry)

        # Return the newest-first results.
        return sorted(results, key=lambda item: item.created_at, reverse=True)

    # Build small dashboard metrics for the UI.
    def get_dashboard_metrics(self):
        # Count all entries.
        entry_count = len(self.entries)
        # Count all written words.
        word_count = sum(len(entry.content.split()) for entry in self.entries)
        # Count topics for quick nostalgia insights.
        topic_frequency = Counter(entry.topic.strip().lower() for entry in self.entries if entry.topic.strip())
        # Determine the most frequent topic label.
        favorite_topic = topic_frequency.most_common(1)[0][0].title() if topic_frequency else "None yet"
        # Return the metrics dictionary.
        return {
            "entries": entry_count,
            "words": word_count,
            "favorite_topic": favorite_topic,
        }
