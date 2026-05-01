# Import tkinter for the root window.
import tkinter as tk
# Import messagebox for startup feedback.
from tkinter import messagebox
# Import the app config.
from app import config
# Import the controller.
from app.controllers.journal_controller import JournalController
# Import the repository implementation.
from app.repositories.json_repository import JsonJournalRepository
# Import the service layer.
from app.services.journal_service import JournalService
# Import the main MVC view.
from app.views.main_view import MainView


# Start the desktop journal application.
def main():
    try:
        # Create the repository.
        repository = JsonJournalRepository(config.DATA_FILE_PATH)
        # Create the service layer.
        service = JournalService(repository)
        # Load existing journal entries.
        service.initialize()
        # Create the controller layer.
        controller = JournalController(service)
    except Exception as error:
        # Create a temporary hidden root for the error dialog.
        temp_root = tk.Tk()
        # Hide the temporary root window.
        temp_root.withdraw()
        # Show the startup error.
        messagebox.showerror("Startup Error", str(error))
        # Destroy the temporary root.
        temp_root.destroy()
        # Stop startup.
        return

    # Create the main Tk root.
    root = tk.Tk()
    # Build the main MVC view.
    MainView(root, controller)
    # Run the event loop.
    root.mainloop()


# Run the app only when this file is executed directly.
if __name__ == "__main__":
    # Start the application.
    main()
