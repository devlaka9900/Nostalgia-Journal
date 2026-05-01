# Import tkinter for base widgets.
import tkinter as tk
# Import ttk for themed widgets.
from tkinter import ttk
# Import the scrolled text widget.
from tkinter.scrolledtext import ScrolledText
# Import messagebox dialogs.
from tkinter import messagebox
# Import datetime for showing the current date and time.
from datetime import datetime
# Import shared config values.
from app import config
# Import the style builder.
from app.views.styles import setup_styles


# Represent the main application view in MVC.
class MainView:
    # Initialize the main view.
    def __init__(self, root, controller):
        # Store the root window.
        self.root = root
        # Store the controller.
        self.controller = controller
        # Create the filter month variable.
        self.filter_month_var = tk.StringVar(value="All")
        # Create the filter year variable.
        self.filter_year_var = tk.StringVar(value="All")
        # Create the topic input variable.
        self.topic_var = tk.StringVar()
        # Store the timer id for the live clock.
        self.clock_job = None

        # Configure the root window.
        self._configure_root()
        # Apply shared ttk styles.
        setup_styles()
        # Build the full user interface.
        self._build_ui()
        # Load the first screen state.
        self.refresh_all()
        # Attach this view to the controller.
        self.controller.bind_view(self)
        # Start the live clock update.
        self.start_clock()

    # Configure the main root window.
    def _configure_root(self):
        # Set the application title.
        self.root.title(config.APP_TITLE)
        # Set the default size.
        self.root.geometry(f"{config.WINDOW_WIDTH}x{config.WINDOW_HEIGHT}")
        # Set the minimum size.
        self.root.minsize(config.MIN_WIDTH, config.MIN_HEIGHT)
        # Apply the background color.
        self.root.configure(bg=config.MAIN_BG)

    # Build the main window layout.
    def _build_ui(self):
        # Create the outer frame.
        main_frame = ttk.Frame(self.root, padding=16)
        # Pack the outer frame.
        main_frame.pack(fill="both", expand=True)

        # Configure the layout columns.
        main_frame.columnconfigure(0, weight=2)
        # Configure the layout columns.
        main_frame.columnconfigure(1, weight=3)
        # Configure the layout rows.
        main_frame.rowconfigure(1, weight=1)

        # Create the nostalgic banner card.
        banner = tk.Frame(
            main_frame,
            bg=config.PANEL_BG,
            bd=1,
            relief="solid",
            highlightbackground=config.BORDER,
            highlightthickness=1,
        )
        # Place the banner card.
        banner.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))

        # Create the banner title.
        banner_title = tk.Label(
            banner,
            text="Private Files",
            bg=config.PANEL_BG,
            fg=config.TEXT_PRIMARY,
            font=("Georgia", 22, "bold"),
            anchor="w",
        )
        # Place the banner title.
        banner_title.pack(fill="x", padx=18, pady=(14, 4))

        # Create the banner subtitle.
        banner_subtitle = tk.Label(
            banner,
            text="A warm little archive for your thoughts, memories, and late-night reflections.",
            bg=config.PANEL_BG,
            fg=config.TEXT_MUTED,
            font=("Georgia", 11, "italic"),
            anchor="w",
        )
        # Place the banner subtitle.
        banner_subtitle.pack(fill="x", padx=18, pady=(0, 14))

        # Create the left entry panel.
        entry_frame = ttk.LabelFrame(main_frame, text="Write a New Entry", padding=14)
        # Place the left entry panel.
        entry_frame.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

        # Create the right journal panel.
        book_frame = ttk.LabelFrame(main_frame, text="Journal Archive", padding=14)
        # Place the right journal panel.
        book_frame.grid(row=1, column=1, sticky="nsew")

        # Allow the book frame to stretch.
        book_frame.columnconfigure(0, weight=1)
        # Allow the book frame rows to stretch.
        book_frame.rowconfigure(3, weight=1)

        # Create the date, time, and quote card.
        time_quote_frame = tk.Frame(
            entry_frame,
            bg=config.PANEL_BG,
            bd=1,
            relief="solid",
            highlightbackground=config.BORDER,
            highlightthickness=1,
        )
        # Place the date, time, and quote card.
        time_quote_frame.pack(fill="x", pady=(0, 12))

        # Create the section title.
        section_title = tk.Label(
            time_quote_frame,
            text="Today’s Moment",
            bg=config.PANEL_BG,
            fg=config.TEXT_MUTED,
            font=("Georgia", 10, "bold"),
            anchor="w",
        )
        # Place the section title.
        section_title.pack(fill="x", padx=12, pady=(10, 4))

        # Create the current date label.
        self.current_date_label = tk.Label(
            time_quote_frame,
            text="",
            bg=config.PANEL_BG,
            fg=config.TEXT_PRIMARY,
            font=("Georgia", 14, "bold"),
            anchor="center",
        )
        # Place the current date label.
        self.current_date_label.pack(fill="x", padx=12, pady=(2, 2))

        # Create the current time label.
        self.current_time_label = tk.Label(
            time_quote_frame,
            text="",
            bg=config.PANEL_BG,
            fg=config.ACCENT_DARK,
            font=("Georgia", 22, "bold"),
            anchor="center",
        )
        # Place the current time label.
        self.current_time_label.pack(fill="x", padx=12, pady=(0, 6))

        # Create the quote label.
        quote_label = tk.Label(
            time_quote_frame,
            text="“Until I Rich”",
            bg=config.PANEL_BG,
            fg=config.ACCENT,
            font=("Georgia", 16, "bold italic"),
            anchor="center",
        )
        # Place the quote label.
        quote_label.pack(fill="x", padx=12, pady=(4, 2))

        # Create the quote subtitle label.
        quote_subtitle = tk.Label(
            time_quote_frame,
            text="Keep writing. Keep building. Keep becoming.",
            bg=config.PANEL_BG,
            fg=config.TEXT_MUTED,
            font=("Georgia", 10, "italic"),
            anchor="center",
        )
        # Place the quote subtitle label.
        quote_subtitle.pack(fill="x", padx=12, pady=(0, 10))

        # Create the topic label.
        ttk.Label(entry_frame, text="Topic:").pack(anchor="w", pady=(0, 6))

        # Create the topic entry field.
        self.topic_entry = ttk.Entry(entry_frame, textvariable=self.topic_var, width=50)
        # Place the topic entry field.
        self.topic_entry.pack(fill="x", pady=(0, 12))

        # Create the journal label.
        ttk.Label(entry_frame, text="Journal Text:").pack(anchor="w", pady=(0, 6))

        # Create the journal text area.
        self.journal_text = ScrolledText(
            entry_frame,
            wrap="word",
            height=22,
            font=("Georgia", 12),
            bg="#FFF9EF",
            fg=config.TEXT_PRIMARY,
            insertbackground=config.TEXT_PRIMARY,
            relief="solid",
            borderwidth=1,
            padx=12,
            pady=12,
        )
        # Place the journal text area.
        self.journal_text.pack(fill="both", expand=True, pady=(0, 12))

        # Create the button row frame.
        button_row = ttk.Frame(entry_frame)
        # Place the button row frame.
        button_row.pack(fill="x")

        # Configure the button row columns.
        button_row.columnconfigure(0, weight=1)
        # Configure the button row columns.
        button_row.columnconfigure(1, weight=1)

        # Create the save button.
        ttk.Button(
            button_row,
            text="Save Entry",
            command=self.handle_add_entry,
            style="Primary.TButton",
        ).grid(row=0, column=0, sticky="ew", padx=(0, 6))

        # Create the clear button.
        ttk.Button(
            button_row,
            text="Clear Page",
            command=self.clear_form,
            style="Secondary.TButton",
        ).grid(row=0, column=1, sticky="ew")

        # Create the archive helper label.
        archive_note = ttk.Label(
            book_frame,
            text="Double-click an entry to open the nostalgic interactive viewer.",
            style="Muted.TLabel",
        )
        # Place the archive helper label.
        archive_note.grid(row=0, column=0, sticky="w", pady=(0, 10))

        # Create the filter toolbar.
        filter_frame = ttk.Frame(book_frame)
        # Place the filter toolbar.
        filter_frame.grid(row=1, column=0, sticky="ew", pady=(0, 10))

        # Create the month label.
        ttk.Label(filter_frame, text="Month:").grid(row=0, column=0, padx=(0, 6), pady=4)

        # Create the month combobox.
        self.month_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.filter_month_var,
            state="readonly",
            width=14,
        )
        # Place the month combobox.
        self.month_combo.grid(row=0, column=1, padx=(0, 12), pady=4)
        # Bind the month selection event.
        self.month_combo.bind("<<ComboboxSelected>>", lambda event: self.refresh_tree())

        # Create the year label.
        ttk.Label(filter_frame, text="Year:").grid(row=0, column=2, padx=(0, 6), pady=4)

        # Create the year combobox.
        self.year_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.filter_year_var,
            state="readonly",
            width=10,
        )
        # Place the year combobox.
        self.year_combo.grid(row=0, column=3, padx=(0, 12), pady=4)
        # Bind the year selection event.
        self.year_combo.bind("<<ComboboxSelected>>", lambda event: self.refresh_tree())

        # Create the show all button.
        ttk.Button(
            filter_frame,
            text="Show All",
            command=self.reset_filters,
            style="Secondary.TButton",
        ).grid(row=0, column=4, padx=(0, 12), pady=4)

        # Create the delete button.
        ttk.Button(
            filter_frame,
            text="Delete Selected",
            command=self.handle_delete_selected_entry,
            style="Secondary.TButton",
        ).grid(row=0, column=5, pady=4)

        # Create the archive card frame.
        tree_wrapper = tk.Frame(
            book_frame,
            bg=config.PANEL_BG,
            bd=1,
            relief="solid",
            highlightbackground=config.BORDER,
            highlightthickness=1,
        )
        # Place the archive card frame.
        tree_wrapper.grid(row=3, column=0, sticky="nsew")

        # Configure the tree wrapper columns.
        tree_wrapper.columnconfigure(0, weight=1)
        # Configure the tree wrapper rows.
        tree_wrapper.rowconfigure(0, weight=1)

        # Create the tree widget.
        self.tree = ttk.Treeview(
            tree_wrapper,
            columns=("date", "time", "topic"),
            show="headings",
        )
        # Set the date heading.
        self.tree.heading("date", text="Date")
        # Set the time heading.
        self.tree.heading("time", text="Time")
        # Set the topic heading.
        self.tree.heading("topic", text="Topic")

        # Configure the date column.
        self.tree.column("date", width=120, anchor="center")
        # Configure the time column.
        self.tree.column("time", width=110, anchor="center")
        # Configure the topic column.
        self.tree.column("topic", width=420, anchor="w")

        # Create the scrollbar.
        scrollbar = ttk.Scrollbar(tree_wrapper, orient="vertical", command=self.tree.yview)
        # Connect the tree to the scrollbar.
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Place the tree.
        self.tree.grid(row=0, column=0, sticky="nsew", padx=(8, 0), pady=8)
        # Place the scrollbar.
        scrollbar.grid(row=0, column=1, sticky="ns", pady=8, padx=(0, 8))

        # Bind double-click to open the viewer.
        self.tree.bind("<Double-1>", self.handle_open_selected_entry)

        # Focus the topic entry initially.
        self.topic_entry.focus_set()

    # Refresh every dynamic area of the screen.
    def refresh_all(self):
        # Refresh filters first.
        self.refresh_filters()
        # Refresh the archive tree.
        self.refresh_tree()
        # Refresh the date and time section.
        self.refresh_metrics()

    # Refresh the date and time section.
    def refresh_metrics(self):
        # Update the current date and time labels once immediately.
        self.update_datetime_labels()

    # Update the current date and time labels.
    def update_datetime_labels(self):
        # Get the current date and time.
        now = datetime.now()
        # Format the current date.
        current_date = now.strftime("%A, %d %B %Y")
        # Format the current time.
        current_time = now.strftime("%I:%M:%S %p")
        # Update the date label.
        self.current_date_label.config(text=current_date)
        # Update the time label.
        self.current_time_label.config(text=current_time)

    # Start the live clock loop.
    def start_clock(self):
        # Cancel the old scheduled job if one already exists.
        if self.clock_job is not None:
            self.root.after_cancel(self.clock_job)

        # Update the labels now.
        self.update_datetime_labels()
        # Schedule the next update after one second.
        self.clock_job = self.root.after(1000, self.start_clock)

    # Refresh available month and year values.
    def refresh_filters(self):
        # Ask the controller for filter values.
        month_values, year_values = self.controller.get_filter_values()

        # Apply the month values.
        self.month_combo["values"] = month_values
        # Apply the year values.
        self.year_combo["values"] = year_values

        # Keep the current month valid.
        if self.filter_month_var.get() not in month_values:
            self.filter_month_var.set("All")

        # Keep the current year valid.
        if self.filter_year_var.get() not in year_values:
            self.filter_year_var.set("All")

    # Refresh the archive list based on active filters.
    def refresh_tree(self):
        # Remove old rows.
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Load filtered entries from the controller.
        entries = self.controller.get_entries(
            self.filter_month_var.get(),
            self.filter_year_var.get(),
        )

        # Insert the rows into the tree.
        for entry in entries:
            self.tree.insert(
                "",
                tk.END,
                iid=entry.entry_id,
                values=(entry.date, entry.time, entry.topic),
            )

    # Clear the writing form.
    def clear_form(self):
        # Clear the topic input.
        self.topic_var.set("")
        # Clear the journal text.
        self.journal_text.delete("1.0", tk.END)
        # Return focus to the topic field.
        self.topic_entry.focus_set()

    # Reset the archive filters.
    def reset_filters(self):
        # Reset the month value.
        self.filter_month_var.set("All")
        # Reset the year value.
        self.filter_year_var.set("All")
        # Refresh the tree.
        self.refresh_tree()

    # Handle clicking the save button.
    def handle_add_entry(self):
        # Read the topic.
        topic = self.topic_var.get()
        # Read the content.
        content = self.journal_text.get("1.0", tk.END)

        # Ask the controller to create the entry.
        success = self.controller.create_entry(topic, content)

        # Stop when creation fails.
        if not success:
            return

        # Refresh the full UI.
        self.refresh_all()
        # Clear the form.
        self.clear_form()

    # Handle deletion of the selected tree row.
    def handle_delete_selected_entry(self):
        # Read the current selection.
        selected_items = self.tree.selection()

        # Stop when nothing is selected.
        if not selected_items:
            messagebox.showwarning("No Selection", "Please select an entry to delete.")
            return

        # Read the selected id.
        entry_id = selected_items[0]

        # Ask the controller to delete the entry.
        success = self.controller.delete_entry(entry_id)

        # Refresh the UI when deletion succeeds.
        if success:
            self.refresh_all()

    # Handle opening the nostalgic viewer.
    def handle_open_selected_entry(self, event=None):
        # Read the current selection.
        selected_items = self.tree.selection()

        # Stop when nothing is selected.
        if not selected_items:
            return

        # Read the selected id.
        entry_id = selected_items[0]

        # Ask the controller to open the viewer.
        self.controller.open_viewer(self.root, entry_id)