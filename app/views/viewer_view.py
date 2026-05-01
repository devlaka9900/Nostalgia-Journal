# Import tkinter for core windowing.
import tkinter as tk
# Import ttk for themed widgets.
from tkinter import ttk
# Import messagebox for quick feedback.
from tkinter import messagebox
# Import the scrollable text widget.
from tkinter.scrolledtext import ScrolledText
# Import the shared config.
from app import config


# Display a nostalgic and interactive reading window.
class JournalViewerView:
    # Initialize the viewer.
    def __init__(self, parent, entry):
        # Store the parent root.
        self.parent = parent
        # Store the entry object.
        self.entry = entry
        # Track the current font size.
        self.font_size = 14
        # Track the current viewer mode.
        self.is_dusk_mode = False
        # Track whether word wrapping is enabled.
        self.wrap_mode = tk.WORD
        # Create a search text variable.
        self.search_var = tk.StringVar()
        # Create a status variable.
        self.status_var = tk.StringVar(value="Ready to read")
        # Create a progress variable.
        self.progress_var = tk.DoubleVar(value=0.0)
        # Build the full user interface.
        self._build()
        # Populate dynamic metrics.
        self._update_stats()
        # Apply the initial visual mode.
        self._apply_mode()

    # Build the viewer window widgets.
    def _build(self):
        # Create the top-level window.
        self.window = tk.Toplevel(self.parent)
        # Set the window title.
        self.window.title(f"Journal Viewer - {self.entry.topic}")
        # Set the initial size.
        self.window.geometry("1120x760")
        # Set the minimum size.
        self.window.minsize(860, 580)
        # Apply the nostalgic background.
        self.window.configure(bg=config.MAIN_BG)

        # Create the outer shell frame.
        self.shell = tk.Frame(self.window, bg=config.MAIN_BG, padx=18, pady=18)
        # Pack the shell frame.
        self.shell.pack(fill="both", expand=True)

        # Create the header card.
        self.header_card = tk.Frame(self.shell, bg=config.PANEL_BG, bd=1, relief="solid", highlightbackground=config.BORDER, highlightthickness=1)
        # Pack the header card.
        self.header_card.pack(fill="x", pady=(0, 12))

        # Create the title label.
        self.title_label = tk.Label(self.header_card, text=self.entry.topic, bg=config.PANEL_BG, fg=config.TEXT_PRIMARY, font=("Georgia", 22, "bold"), anchor="w")
        # Pack the title label.
        self.title_label.pack(fill="x", padx=18, pady=(16, 4))

        # Build a nostalgic subtitle line.
        subtitle_text = f"Written on {self.entry.date} at {self.entry.time}  •  A memory preserved in ink"
        # Create the subtitle label.
        self.meta_label = tk.Label(self.header_card, text=subtitle_text, bg=config.PANEL_BG, fg=config.TEXT_MUTED, font=("Georgia", 11, "italic"), anchor="w")
        # Pack the subtitle label.
        self.meta_label.pack(fill="x", padx=18, pady=(0, 10))

        # Create the toolbar row.
        self.toolbar = tk.Frame(self.header_card, bg=config.PANEL_BG)
        # Pack the toolbar row.
        self.toolbar.pack(fill="x", padx=18, pady=(0, 14))

        # Create the search entry.
        self.search_entry = ttk.Entry(self.toolbar, textvariable=self.search_var, width=28)
        # Pack the search entry.
        self.search_entry.pack(side="left", padx=(0, 8))
        # Bind the Enter key to search.
        self.search_entry.bind("<Return>", lambda event: self.highlight_search())

        # Create the search button.
        self.search_button = ttk.Button(self.toolbar, text="Find", command=self.highlight_search, style="Secondary.TButton")
        # Pack the search button.
        self.search_button.pack(side="left", padx=(0, 6))

        # Create the clear highlight button.
        self.clear_highlight_button = ttk.Button(self.toolbar, text="Clear Search", command=self.clear_highlights, style="Secondary.TButton")
        # Pack the clear highlight button.
        self.clear_highlight_button.pack(side="left", padx=(0, 12))

        # Create the smaller text button.
        self.font_down_button = ttk.Button(self.toolbar, text="A-", command=self.decrease_font, style="Secondary.TButton")
        # Pack the smaller text button.
        self.font_down_button.pack(side="left", padx=(0, 6))

        # Create the larger text button.
        self.font_up_button = ttk.Button(self.toolbar, text="A+", command=self.increase_font, style="Secondary.TButton")
        # Pack the larger text button.
        self.font_up_button.pack(side="left", padx=(0, 12))

        # Create the wrap toggle button.
        self.wrap_button = ttk.Button(self.toolbar, text="Toggle Wrap", command=self.toggle_wrap, style="Secondary.TButton")
        # Pack the wrap toggle button.
        self.wrap_button.pack(side="left", padx=(0, 6))

        # Create the mode toggle button.
        self.mode_button = ttk.Button(self.toolbar, text="Dusk Mode", command=self.toggle_mode, style="Secondary.TButton")
        # Pack the mode toggle button.
        self.mode_button.pack(side="left", padx=(0, 6))

        # Create the copy button.
        self.copy_button = ttk.Button(self.toolbar, text="Copy Text", command=self.copy_content, style="Secondary.TButton")
        # Pack the copy button.
        self.copy_button.pack(side="left")

        # Create the body area frame.
        self.body_area = tk.Frame(self.shell, bg=config.MAIN_BG)
        # Pack the body area frame.
        self.body_area.pack(fill="both", expand=True)

        # Configure the body area columns.
        self.body_area.grid_columnconfigure(0, weight=3)
        # Configure the side card column.
        self.body_area.grid_columnconfigure(1, weight=1)
        # Configure the body area row.
        self.body_area.grid_rowconfigure(0, weight=1)

        # Create the reading paper frame.
        self.paper_frame = tk.Frame(self.body_area, bg=config.PAPER_BG, bd=1, relief="solid", highlightbackground=config.BORDER, highlightthickness=1)
        # Place the reading paper frame.
        self.paper_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        # Create the progress bar.
        self.progress = ttk.Progressbar(self.paper_frame, orient="horizontal", mode="determinate", variable=self.progress_var, maximum=100)
        # Pack the progress bar.
        self.progress.pack(fill="x", padx=14, pady=(14, 6))

        # Create the progress caption.
        self.progress_label = tk.Label(self.paper_frame, text="Reading progress", bg=config.PAPER_BG, fg=config.TEXT_MUTED, font=("Georgia", 10, "italic"), anchor="w")
        # Pack the progress caption.
        self.progress_label.pack(fill="x", padx=14, pady=(0, 6))

        # Create the content text box.
        self.content_box = ScrolledText(self.paper_frame, wrap=self.wrap_mode, font=("Georgia", self.font_size), bg=config.PAPER_BG, fg=config.TEXT_PRIMARY, insertbackground=config.TEXT_PRIMARY, relief="flat", borderwidth=0, padx=22, pady=18, spacing1=4, spacing2=6, spacing3=8)
        # Pack the content text box.
        self.content_box.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        # Insert the journal content.
        self.content_box.insert("1.0", self.entry.content)
        # Make the content read-only.
        self.content_box.config(state="disabled")
        # Configure the search highlight tag.
        self.content_box.tag_configure("search_match", background=config.HIGHLIGHT, foreground="#2D1F14")
        # Configure the quote highlight tag.
        self.content_box.tag_configure("first_line", foreground=config.ACCENT_DARK, font=("Georgia", self.font_size, "italic"))
        # Apply a small nostalgic emphasis to the first line.
        self.content_box.tag_add("first_line", "1.0", "1.end")

        # Bind scroll and key events to update progress.
        self.content_box.bind("<MouseWheel>", self._schedule_progress_update)
        # Bind Linux scroll up.
        self.content_box.bind("<Button-4>", self._schedule_progress_update)
        # Bind Linux scroll down.
        self.content_box.bind("<Button-5>", self._schedule_progress_update)
        # Bind keyboard navigation.
        self.content_box.bind("<KeyRelease>", self._schedule_progress_update)

        # Create the side insights card.
        self.side_card = tk.Frame(self.body_area, bg=config.PANEL_BG, bd=1, relief="solid", highlightbackground=config.BORDER, highlightthickness=1)
        # Place the side insights card.
        self.side_card.grid(row=0, column=1, sticky="nsew")

        # Create the card title.
        self.side_title = tk.Label(self.side_card, text="Memory Notes", bg=config.PANEL_BG, fg=config.TEXT_PRIMARY, font=("Georgia", 15, "bold"), anchor="w")
        # Pack the card title.
        self.side_title.pack(fill="x", padx=16, pady=(16, 10))

        # Create the nostalgic quote label.
        quote_text = self.entry.content.splitlines()[0].strip() if self.entry.content.splitlines() else self.entry.content[:80].strip()
        # Normalize an empty quote preview.
        quote_text = quote_text if quote_text else "A quiet page waiting to be remembered."
        # Create the quote card label.
        self.quote_label = tk.Label(self.side_card, text=f'“{quote_text[:140]}”', justify="left", wraplength=240, bg="#F3E1BE", fg="#5B412C", font=("Georgia", 11, "italic"), padx=14, pady=14)
        # Pack the quote label.
        self.quote_label.pack(fill="x", padx=16, pady=(0, 12))

        # Create the stats heading.
        self.stats_heading = tk.Label(self.side_card, text="Reading Snapshot", bg=config.PANEL_BG, fg=config.TEXT_MUTED, font=("Georgia", 10, "bold"), anchor="w")
        # Pack the stats heading.
        self.stats_heading.pack(fill="x", padx=16, pady=(0, 8))

        # Create the words stat label.
        self.words_label = tk.Label(self.side_card, text="Words: 0", bg=config.PANEL_BG, fg=config.TEXT_PRIMARY, font=("Georgia", 11), anchor="w")
        # Pack the words stat label.
        self.words_label.pack(fill="x", padx=16, pady=4)

        # Create the characters stat label.
        self.chars_label = tk.Label(self.side_card, text="Characters: 0", bg=config.PANEL_BG, fg=config.TEXT_PRIMARY, font=("Georgia", 11), anchor="w")
        # Pack the characters stat label.
        self.chars_label.pack(fill="x", padx=16, pady=4)

        # Create the reading time label.
        self.read_time_label = tk.Label(self.side_card, text="Estimated read: 0 min", bg=config.PANEL_BG, fg=config.TEXT_PRIMARY, font=("Georgia", 11), anchor="w")
        # Pack the reading time label.
        self.read_time_label.pack(fill="x", padx=16, pady=4)

        # Create the nostalgia mood label.
        self.mood_label = tk.Label(self.side_card, text="Mood: Reflective archive", bg=config.PANEL_BG, fg=config.TEXT_PRIMARY, font=("Georgia", 11), anchor="w")
        # Pack the mood label.
        self.mood_label.pack(fill="x", padx=16, pady=(4, 18))

        # Create the footer status bar.
        self.footer = tk.Frame(self.shell, bg=config.PANEL_BG, bd=1, relief="solid", highlightbackground=config.BORDER, highlightthickness=1)
        # Pack the footer.
        self.footer.pack(fill="x", pady=(12, 0))

        # Create the status label.
        self.status_label = tk.Label(self.footer, textvariable=self.status_var, bg=config.PANEL_BG, fg=config.TEXT_MUTED, font=("Georgia", 10, "italic"), anchor="w")
        # Pack the status label.
        self.status_label.pack(fill="x", padx=14, pady=10)

        # Keep the viewer above the root stack.
        self.window.transient(self.parent)
        # Focus the viewer immediately.
        self.window.focus_set()

    # Update metrics in the side panel.
    def _update_stats(self):
        # Split the content into words.
        words = self.entry.content.split()
        # Count the words.
        word_count = len(words)
        # Count the characters.
        char_count = len(self.entry.content)
        # Estimate reading time at 200 words per minute.
        read_minutes = max(1, round(word_count / 200)) if word_count else 0
        # Update the words label.
        self.words_label.config(text=f"Words: {word_count}")
        # Update the characters label.
        self.chars_label.config(text=f"Characters: {char_count}")
        # Update the read time label.
        self.read_time_label.config(text=f"Estimated read: {read_minutes} min")
        # Update the status line.
        self.status_var.set(f"This page holds {word_count} words and {char_count} characters.")
        # Refresh the progress state.
        self._update_progress()

    # Increase the reading font size.
    def increase_font(self):
        # Raise the font size within a comfortable limit.
        self.font_size = min(24, self.font_size + 1)
        # Apply the new font size.
        self._apply_font_size()

    # Decrease the reading font size.
    def decrease_font(self):
        # Reduce the font size within a comfortable limit.
        self.font_size = max(11, self.font_size - 1)
        # Apply the new font size.
        self._apply_font_size()

    # Apply the active font size to the content.
    def _apply_font_size(self):
        # Unlock the text widget temporarily for tag updates.
        self.content_box.config(state="normal")
        # Apply the font size to the main content.
        self.content_box.config(font=("Georgia", self.font_size))
        # Reconfigure the first line styling.
        self.content_box.tag_configure("first_line", foreground=config.ACCENT_DARK, font=("Georgia", self.font_size, "italic"))
        # Lock the widget again.
        self.content_box.config(state="disabled")
        # Update the footer message.
        self.status_var.set(f"Reader font size set to {self.font_size}.")

    # Toggle between paper mode and dusk mode.
    def toggle_mode(self):
        # Flip the active mode.
        self.is_dusk_mode = not self.is_dusk_mode
        # Apply the new colors.
        self._apply_mode()

    # Apply the active color mode.
    def _apply_mode(self):
        # Check whether dusk mode is enabled.
        if self.is_dusk_mode:
            # Update the main paper colors for dusk mode.
            paper_bg = config.DUSK_BG
            # Update the reading ink color for dusk mode.
            paper_fg = config.DUSK_FG
            # Update the progress caption label.
            self.progress_label.config(bg=paper_bg, fg="#D9CDBA")
            # Update the button label text.
            self.mode_button.config(text="Paper Mode")
            # Update the footer status.
            self.status_var.set("Dusk mode enabled for late-night reading.")
        else:
            # Restore the paper colors.
            paper_bg = config.PAPER_BG
            # Restore the ink color.
            paper_fg = config.TEXT_PRIMARY
            # Update the progress caption label.
            self.progress_label.config(bg=paper_bg, fg=config.TEXT_MUTED)
            # Update the button label text.
            self.mode_button.config(text="Dusk Mode")
            # Update the footer status.
            self.status_var.set("Paper mode enabled for a warm nostalgic feel.")

        # Apply the current shell and text colors.
        self.paper_frame.config(bg=paper_bg)
        # Apply the content colors.
        self.content_box.config(bg=paper_bg, fg=paper_fg, insertbackground=paper_fg)

    # Toggle wrapping in the content box.
    def toggle_wrap(self):
        # Switch between wrapped and unwrapped text.
        self.wrap_mode = tk.NONE if self.wrap_mode == tk.WORD else tk.WORD
        # Apply the new wrap mode.
        self.content_box.config(wrap=self.wrap_mode)
        # Update the status line.
        self.status_var.set("Wrap toggled for the reading page.")

    # Highlight all matches of the search string.
    def highlight_search(self):
        # Read and normalize the query.
        query = self.search_var.get().strip()
        # Remove older highlights first.
        self.clear_highlights()
        # Stop when the query is empty.
        if not query:
            self.status_var.set("Type a word or phrase to search this memory.")
            return

        # Unlock the widget temporarily for tag operations.
        self.content_box.config(state="normal")
        # Start searching from the beginning.
        start_index = "1.0"
        # Prepare the match counter.
        match_count = 0

        while True:
            # Search for the next occurrence.
            start_index = self.content_box.search(query, start_index, stopindex=tk.END, nocase=True)
            # Stop when there are no more matches.
            if not start_index:
                break
            # Compute the end index of the match.
            end_index = f"{start_index}+{len(query)}c"
            # Add the search highlight tag.
            self.content_box.tag_add("search_match", start_index, end_index)
            # Move the search cursor forward.
            start_index = end_index
            # Count this match.
            match_count += 1

        # Jump to the first match when available.
        ranges = self.content_box.tag_ranges("search_match")
        # Scroll to the first range.
        if ranges:
            self.content_box.see(ranges[0])

        # Lock the widget again.
        self.content_box.config(state="disabled")
        # Update the footer status.
        self.status_var.set(f"Found {match_count} match(es) for '{query}'.")
        # Update progress after scrolling.
        self._update_progress()

    # Remove all search highlights.
    def clear_highlights(self):
        # Unlock the widget temporarily for tag operations.
        self.content_box.config(state="normal")
        # Remove the search highlight tag from all text.
        self.content_box.tag_remove("search_match", "1.0", tk.END)
        # Lock the widget again.
        self.content_box.config(state="disabled")

    # Copy the journal content to the clipboard.
    def copy_content(self):
        try:
            # Clear the clipboard first.
            self.window.clipboard_clear()
            # Append the content to the clipboard.
            self.window.clipboard_append(self.entry.content)
            # Notify the user.
            self.status_var.set("Entry text copied to the clipboard.")
        except Exception as error:
            # Show an error dialog if clipboard access fails.
            messagebox.showerror("Copy Failed", str(error))

    # Schedule a progress update after scroll events.
    def _schedule_progress_update(self, event=None):
        # Queue the real update so the scroll completes first.
        self.window.after(30, self._update_progress)

    # Update the reading progress bar.
    def _update_progress(self):
        # Read the first visible fraction.
        first_visible, last_visible = self.content_box.yview()
        # Convert the bottom visible fraction into a percent.
        progress = max(0.0, min(100.0, last_visible * 100))
        # Update the progress variable.
        self.progress_var.set(progress)
