# Import messagebox dialogs.
from tkinter import messagebox
# Import the viewer view.
from app.views.viewer_view import JournalViewerView


# Connect the service layer with the user interface.
class JournalController:
    # Initialize the controller.
    def __init__(self, service):
        # Store the journal service.
        self.service = service
        # Prepare a placeholder for the main view.
        self.main_view = None

    # Attach the main view to this controller.
    def bind_view(self, view) -> None:
        # Store the main view reference.
        self.main_view = view

    # Load filter values for the view.
    def get_filter_values(self):
        # Return values from the service.
        return self.service.get_filter_values()

    # Load metrics for the view.
    def get_metrics(self):
        # Return metrics from the service.
        return self.service.get_dashboard_metrics()

    # Load entries for the current filters.
    def get_entries(self, month: str, year: str):
        # Return filtered entries from the service.
        return self.service.get_filtered_entries(month=month, year=year)

    # Handle creating a new entry.
    def create_entry(self, topic: str, content: str) -> bool:
        try:
            # Ask the service to create the entry.
            self.service.add_entry(topic=topic, content=content)
            # Inform the user about the success.
            messagebox.showinfo("Saved", "Journal entry saved successfully.")
            # Return success.
            return True
        except ValueError as error:
            # Show validation feedback.
            messagebox.showwarning("Validation Error", str(error))
            # Return failure.
            return False
        except Exception as error:
            # Show unexpected error feedback.
            messagebox.showerror("Error", str(error))
            # Return failure.
            return False

    # Handle deleting a selected entry.
    def delete_entry(self, entry_id: str) -> bool:
        # Fetch the target entry first.
        entry = self.service.get_entry_by_id(entry_id)
        # Stop if the entry no longer exists.
        if not entry:
            messagebox.showerror("Error", "Selected entry could not be found.")
            return False

        # Ask for deletion confirmation.
        confirmed = messagebox.askyesno(
            "Delete Entry",
            f"Are you sure you want to delete this entry?\n\nTopic: {entry.topic}\nDate: {entry.date} {entry.time}",
        )

        # Stop when the user cancels.
        if not confirmed:
            return False

        try:
            # Ask the service to delete the entry.
            deleted = self.service.delete_entry(entry_id)
            # Show a failure if the entry was not removed.
            if not deleted:
                messagebox.showerror("Error", "Entry could not be deleted.")
                return False
            # Show a success message.
            messagebox.showinfo("Deleted", "Journal entry deleted successfully.")
            # Return success.
            return True
        except Exception as error:
            # Show unexpected error feedback.
            messagebox.showerror("Error", str(error))
            # Return failure.
            return False

    # Open the detailed viewer for one entry.
    def open_viewer(self, parent, entry_id: str) -> None:
        # Fetch the selected entry.
        entry = self.service.get_entry_by_id(entry_id)
        # Stop if the entry is missing.
        if not entry:
            return
        # Launch the nostalgic viewer window.
        JournalViewerView(parent, entry)
