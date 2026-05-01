# Import the os module for file and path operations.
import os
# Import the sys module for frozen executable detection.
import sys

# Define the application title.
APP_TITLE = "Nostalgia Diary"
# Define the initial width of the main window.
WINDOW_WIDTH = 1360
# Define the initial height of the main window.
WINDOW_HEIGHT = 820
# Define the minimum width of the main window.
MIN_WIDTH = 1100
# Define the minimum height of the main window.
MIN_HEIGHT = 680


# Return the folder that should be used for persistent app data.
def get_data_directory() -> str:
    # Check whether the app is running from a PyInstaller executable.
    if getattr(sys, "frozen", False):
        # Start with the folder that contains the executable.
        exe_dir = os.path.dirname(sys.executable)
        try:
            # Build a small write test file path.
            test_file_path = os.path.join(exe_dir, ".write_test.tmp")
            # Try creating the write test file.
            with open(test_file_path, "w", encoding="utf-8") as test_file:
                # Write a tiny marker into the test file.
                test_file.write("ok")
            # Remove the temporary write test file.
            os.remove(test_file_path)
            # Use the executable folder when it is writable.
            return exe_dir
        except Exception:
            # Fall back to the user's AppData folder when the exe folder is not writable.
            pass

        # Get the roaming AppData folder or fall back to the user's home directory.
        appdata_dir = os.getenv("APPDATA") or os.path.expanduser("~")
        # Build the application data folder path.
        data_dir = os.path.join(appdata_dir, "NostalgiaDiary")
        # Create the application data folder when needed.
        os.makedirs(data_dir, exist_ok=True)
        # Return the writable AppData folder.
        return data_dir

    # Build the project root folder path when running the Python source directly.
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# Define the base directory used for persistent application data.
BASE_DIR = get_data_directory()
# Define the full path of the JSON data file.
DATA_FILE_PATH = os.path.join(BASE_DIR, "journal_entries.json")

# Define the main warm parchment background.
MAIN_BG = "#E9DDC7"
# Define the panel background color.
PANEL_BG = "#F6EBD7"
# Define the soft ink text color.
TEXT_PRIMARY = "#3E2F22"
# Define the muted secondary text color.
TEXT_MUTED = "#6C5A49"
# Define the accent color for buttons and highlights.
ACCENT = "#8C5E3C"
# Define the deeper accent color for active states.
ACCENT_DARK = "#6F472B"
# Define the paper reading background.
PAPER_BG = "#FBF3E3"
# Define the notebook edge color.
BORDER = "#C9B79C"
# Define the tree row background color.
TREE_BG = "#FFF8EC"
# Define the nostalgic gold highlight color.
HIGHLIGHT = "#E3C27A"
# Define the dusk mode background color for the viewer.
DUSK_BG = "#2F241C"
# Define the dusk mode foreground color for the viewer.
DUSK_FG = "#F2E7D5"