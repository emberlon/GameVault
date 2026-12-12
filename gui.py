
import tkinter as tk
from tkinter import ttk, messagebox
import main as core

class GameVaultGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("GameVault")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        self.setup_style()

        core.load_collection()

        self.create_widgets()
        self.refresh_games()

    def setup_style(self):
        self.root.configure(bg="#171923")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#242938",
            foreground="#E2E8F0",
            fieldbackground="#242938",
            rowheight=35,
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#30384A",
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=10
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "#FFFFFF")]
        )

    def create_widgets(self):
        header = tk.Frame(self.root, bg="#171923")
        header.pack(fill="x", padx=30, pady=25)

        title = tk.Label(
            header,
            text="GAMEVAULT",
            font=("Segoe UI", 26, "bold"),
            fg="#60A5FA",
            bg="#171923"
        )
        title.pack(side="left")

        subtitle = tk.Label(
            header,
            text="YOUR PERSONAL GAME COLLECTION",
            font=("Segoe UI", 10),
            fg="#94A3B8",
            bg="#171923"
        )
        subtitle.pack(side="left", padx=18, pady=12)

        stats = tk.Frame(self.root, bg="#171923")
        stats.pack(fill="x", padx=30, pady=10)

        self.total_label = self.create_stat_card(
            stats, "TOTAL GAMES", "0"
        )
        self.completed_label = self.create_stat_card(
            stats, "COMPLETED", "0"
        )
        self.platform_label = self.create_stat_card(
            stats, "PLATFORMS", "0"
        )

        library = tk.Frame(self.root, bg="#171923")
        library.pack(fill="both", expand=True, padx=30, pady=20)

        toolbar = tk.Frame(library, bg="#171923")
        toolbar.pack(fill="x", pady=(0, 12))

        tk.Label(
            toolbar,
            text="YOUR LIBRARY",
            font=("Segoe UI", 15, "bold"),
            fg="#FFFFFF",
            bg="#171923"
        ).pack(side="left")

        buttons = tk.Frame(toolbar, bg="#171923")
        buttons.pack(side="right", padx=(10, 0))

        self.create_button(
            buttons, "ADD GAME", self.add_game, "#2563EB"
        )
        self.create_button(
            buttons, "EDIT", self.edit_game, "#475569"
        )
        self.create_button(
            buttons, "REMOVE", self.remove_game, "#991B1B"
        )

        self.search_var = tk.StringVar()

        search = tk.Entry(
            toolbar,
            textvariable=self.search_var,
            font=("Segoe UI", 11),
            bg="#242938",
            fg="#FFFFFF",
            insertbackground="#FFFFFF",
            relief="flat",
            width=25
        )
        search.pack(side="right", ipady=8)

        search.insert(0, "Search games...")
        search.config(fg="#94A3B8")

        def clear_placeholder(event):
            if self.search_var.get() == "Search games...":
                search.delete(0, tk.END)
        search.config(fg="#FFFFFF")

        def restore_placeholder(event):
            if not self.search_var.get().strip():
                search.insert(0, "Search games...")
        search.config(fg="#94A3B8")

        search.bind("<FocusIn>", clear_placeholder)
        search.bind("<FocusOut>", restore_placeholder)

        self.search_var.trace_add(
    "write", lambda *args: self.refresh_games()
)

        columns = (
            "title",
            "platform",
            "genre",
            "year",
            "completed"
        )

        self.game_table = ttk.Treeview(
            library,
            columns=columns,
            show="headings"
        )

        self.game_table.heading("title", text="GAME TITLE")
        self.game_table.heading("platform", text="PLATFORM")
        self.game_table.heading("genre", text="GENRE")
        self.game_table.heading("year", text="YEAR")
        self.game_table.heading("completed", text="STATUS")

        self.game_table.column("title", width=300)
        self.game_table.column("platform", width=170)
        self.game_table.column("genre", width=170)
        self.game_table.column("year", width=100)
        self.game_table.column("completed", width=120)

        self.game_table.pack(fill="both", expand=True)

    def create_button(self, parent, text, command, color):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 9, "bold"),
            bg=color,
            fg="#FFFFFF",
            activebackground=color,
            activeforeground="#FFFFFF",
            relief="flat",
            padx=15,
            pady=9,
            cursor="hand2"
        )
        button.pack(side="left", padx=4)
        return button

    def create_stat_card(self, parent, heading, value):
        card = tk.Frame(
            parent,
            bg="#242938",
            padx=25,
            pady=18
        )
        card.pack(side="left", fill="x", expand=True, padx=6)

        tk.Label(
            card,
            text=heading,
            font=("Segoe UI", 9, "bold"),
            fg="#94A3B8",
            bg="#242938"
        ).pack(anchor="w")

        value_label = tk.Label(
            card,
            text=value,
            font=("Segoe UI", 22, "bold"),
            fg="#60A5FA",
            bg="#242938"
        )
        value_label.pack(anchor="w")

        return value_label

    def refresh_games(self):
        for item in self.game_table.get_children():
            self.game_table.delete(item)

        games = core.game_collection.to_list()

        search_text = self.search_var.get().casefold()

        if search_text == "search games...":
            search_text = ""

        filtered_games = [
            game for game in games
            if search_text in game.title.casefold()
        ]

        for game in filtered_games:
            self.game_table.insert(
                "",
                "end",
                values=(
                    game.title,
                    game.platform,
                    game.genre,
                    game.release_year,
                    "Completed" if game.completed else "In Progress"
                )
            )

        self.total_label.config(text=str(len(games)))

        completed = sum(game.completed for game in games)
        self.completed_label.config(text=str(completed))

        platforms = len(set(game.platform for game in games))
        self.platform_label.config(text=str(platforms))

    def add_game(self):
        self.game_form("Add New Game")

    def edit_game(self):
        selected = self.game_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a game to edit."
            )
            return

        title = self.game_table.item(
            selected[0], "values"
        )[0]

        game = core.game_lookup.get(title)

        if game:
            self.game_form("Edit Game", game)

    def remove_game(self):
        selected = self.game_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a game to remove."
            )
            return

        title = self.game_table.item(
            selected[0], "values"
        )[0]

        game = core.game_lookup.get(title)

        if not game:
            return

        confirm = messagebox.askyesno(
            "Remove Game",
            f"Are you sure you want to remove {title}?"
        )

        if confirm:
            core.game_collection.remove(game)
            core.game_lookup.remove(title)
            core.save_collection()

            self.refresh_games()

            messagebox.showinfo(
                "Game Removed",
                f"{title} was removed successfully."
            )

    def game_form(self, window_title, game=None):
        editing = game is not None

        dialog = tk.Toplevel(self.root)
        dialog.title(window_title)
        dialog.geometry("420x470")
        dialog.configure(bg="#171923")
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(
            dialog,
            text=window_title.upper(),
            font=("Segoe UI", 18, "bold"),
            fg="#60A5FA",
            bg="#171923"
        ).pack(pady=20)

        fields = {}

        for label in ("Title", "Platform", "Genre", "Release Year"):
            tk.Label(
                dialog,
                text=label,
                font=("Segoe UI", 10, "bold"),
                fg="#CBD5E1",
                bg="#171923"
            ).pack(anchor="w", padx=45, pady=(8, 3))

            entry = tk.Entry(
                dialog,
                font=("Segoe UI", 11),
                bg="#242938",
                fg="#FFFFFF",
                insertbackground="#FFFFFF",
                relief="flat"
            )
            entry.pack(fill="x", padx=45, ipady=7)

            fields[label] = entry

        if editing:
            fields["Title"].insert(0, game.title)
            fields["Platform"].insert(0, game.platform)
            fields["Genre"].insert(0, game.genre)
            fields["Release Year"].insert(
                0, str(game.release_year)
            )

        completed_var = tk.BooleanVar(
            value=game.completed if editing else False
        )

        tk.Checkbutton(
            dialog,
            text="Completed",
            variable=completed_var,
            font=("Segoe UI", 10),
            fg="#CBD5E1",
            bg="#171923",
            activebackground="#171923",
            activeforeground="#FFFFFF",
            selectcolor="#242938"
        ).pack(pady=12)

        def save_game():
            title = fields["Title"].get().strip()
            platform = fields["Platform"].get().strip()
            genre = fields["Genre"].get().strip()

            try:
                year = int(fields["Release Year"].get())

                new_game = core.Game(
                    title,
                    platform,
                    genre,
                    year,
                    completed_var.get()
                )

                existing = core.game_lookup.get(title)

                if existing and existing is not game:
                    messagebox.showerror(
                        "Duplicate Game",
                        "A game with that title already exists.",
                        parent=dialog
                    )
                    return

                if editing:
                    old_title = game.title

                    if title != old_title:
                        core.game_lookup.remove(old_title)
                        game.title = new_game.title
                        core.game_lookup.insert(game.title, game)

                    game.platform = new_game.platform
                    game.genre = new_game.genre
                    game.release_year = new_game.release_year
                    game.completed = new_game.completed

                else:
                    core.game_collection.append(new_game)
                    core.game_lookup.insert(new_game.title, new_game)

                core.save_collection()
                self.refresh_games()
                dialog.destroy()

            except ValueError as error:
                messagebox.showerror(
                    "Invalid Information",
                    str(error),
                    parent=dialog
                )

        save_button = tk.Button(
            dialog,
            text="SAVE GAME",
            command=save_game,
            font=("Segoe UI", 10, "bold"),
            bg="#2563EB",
            fg="#FFFFFF",
            activebackground="#1D4ED8",
            activeforeground="#FFFFFF",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2"
        )
        save_button.pack(pady=15)


if __name__ == "__main__":
    root = tk.Tk()
    app = GameVaultGUI(root)
    root.mainloop()
