# Import ttk for themed styling.
from tkinter import ttk
# Import application colors.
from app import config


# Apply the shared nostalgic theme.
def setup_styles():
    # Create the ttk style controller.
    style = ttk.Style()

    try:
        # Try to use the clam theme.
        style.theme_use("clam")
    except Exception:
        # Ignore unsupported theme errors.
        pass

    # Configure base frame styling.
    style.configure("TFrame", background=config.MAIN_BG)
    # Configure label frame styling.
    style.configure("TLabelframe", background=config.PANEL_BG, bordercolor=config.BORDER, borderwidth=1, relief="solid")
    # Configure label frame title styling.
    style.configure("TLabelframe.Label", background=config.PANEL_BG, foreground=config.TEXT_PRIMARY, font=("Georgia", 12, "bold"))
    # Configure normal labels.
    style.configure("TLabel", background=config.MAIN_BG, foreground=config.TEXT_PRIMARY, font=("Georgia", 10))
    # Configure a soft card label style.
    style.configure("Card.TLabel", background=config.PANEL_BG, foreground=config.TEXT_PRIMARY, font=("Georgia", 10))
    # Configure topic statistic labels.
    style.configure("StatValue.TLabel", background=config.PANEL_BG, foreground=config.ACCENT_DARK, font=("Georgia", 17, "bold"))
    # Configure muted helper labels.
    style.configure("Muted.TLabel", background=config.MAIN_BG, foreground=config.TEXT_MUTED, font=("Georgia", 10, "italic"))
    # Configure entry and combo inputs.
    style.configure("TEntry", padding=7, fieldbackground="#FFFDF8")
    # Configure combobox inputs.
    style.configure("TCombobox", padding=6, fieldbackground="#FFFDF8")
    # Configure primary buttons.
    style.configure("Primary.TButton", font=("Georgia", 10, "bold"), padding=9)
    # Map primary button states.
    style.map("Primary.TButton", background=[("active", config.ACCENT_DARK), ("!disabled", config.ACCENT)], foreground=[("!disabled", "#FFF8EE")])
    # Configure secondary buttons.
    style.configure("Secondary.TButton", font=("Georgia", 10), padding=8)
    # Configure tree rows.
    style.configure("Treeview", background=config.TREE_BG, fieldbackground=config.TREE_BG, foreground=config.TEXT_PRIMARY, rowheight=30, font=("Georgia", 10), bordercolor=config.BORDER)
    # Configure tree headings.
    style.configure("Treeview.Heading", background=config.PANEL_BG, foreground=config.TEXT_PRIMARY, font=("Georgia", 10, "bold"), relief="flat")
    # Remove heading hover changes.
    style.map("Treeview.Heading", background=[("active", config.PANEL_BG)])
