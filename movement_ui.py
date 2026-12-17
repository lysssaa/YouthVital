"""Tkinter view for Youth Vital Module 3 (Rise & Active)."""

from datetime import datetime
import tkinter as tk
from tkinter import ttk

from movement_module import MovementModule


BACKGROUND = "#f7f3ec"
CARD = "#fffdfa"
HERO = "#302047"
INK = "#251c32"
MUTED = "#655c70"
LINE = "#e5dcd2"
PLUM = "#624092"
LAVENDER = "#eee6fb"
PEACH = "#ffdfc7"
LIME = "#e9f3b6"
BLUE_WASH = "#dff4f1"
TEAL = "#166359"
AMBER_WASH = "#fff0d7"
FONT = "Segoe UI"


class MovementView(ttk.Frame):
    def __init__(self, parent, movement: MovementModule):
        self._configure_styles(ttk.Style(parent))
        super().__init__(parent, padding=22, style="Move.Page.TFrame")
        self.movement = movement

        self.active_mins_input = tk.StringVar(master=self)
        self.steps_input = tk.StringVar(master=self)
        self.break_completed = tk.BooleanVar(master=self, value=False)
        self.selected_log_idx = tk.StringVar(master=self)
        self.new_mins_input = tk.StringVar(master=self)
        self.new_steps_input = tk.StringVar(master=self)

        self.score = tk.StringVar(master=self)
        self.points = tk.StringVar(master=self)
        self.cross_status = tk.StringVar(master=self)
        self.recommendation = tk.StringVar(master=self)
        self.log_count = tk.StringVar(master=self)
        self.alert = tk.StringVar(master=self)
        self.feedback = tk.StringVar(master=self)

        self.columnconfigure((0, 1), weight=1, uniform="move")
        self.rowconfigure(3, weight=1)
        self._build()
        self._refresh()

    @staticmethod
    def _configure_styles(style):
        style.configure("Move.Page.TFrame", background=BACKGROUND)
        style.configure(
            "Move.Input.TEntry",
            padding=(9, 7),
            fieldbackground=CARD,
            foreground=INK,
            bordercolor=LINE,
            lightcolor=CARD,
            darkcolor=CARD,
        )
        for name, background, foreground, hover in (
            ("Move.Primary.TButton", PLUM, CARD, "#503176"),
            ("Move.Break.TButton", "#c7ebe5", TEAL, "#addfd7"),
            ("Move.Ideas.TButton", "#dce994", "#354407", "#cedf73"),
            ("Move.Secondary.TButton", LAVENDER, HERO, "#dfd2f7"),
        ):
            style.configure(
                name,
                background=background,
                foreground=foreground,
                bordercolor=background,
                lightcolor=background,
                darkcolor=background,
                padding=(12, 8),
                font=(FONT, 10, "bold"),
            )
            style.map(
                name,
                background=[("pressed", hover), ("active", hover)],
                bordercolor=[("focus", "#8d6db2")],
            )

    @staticmethod
    def _label(parent, *, size=10, bold=False, color=INK, **options):
        weight = "bold" if bold else "normal"
        return tk.Label(
            parent,
            bg=parent.cget("background"),
            fg=color,
            font=(FONT, size, weight),
            anchor="w",
            justify="left",
            **options,
        )

    @staticmethod
    def _card(parent, color=CARD):
        return tk.Frame(
            parent,
            bg=color,
            padx=17,
            pady=12,
            highlightthickness=1,
            highlightbackground=LINE,
        )

    def _build(self):
        hero = tk.Frame(self, bg=HERO, padx=23, pady=11)
        hero.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 14))
        hero.columnconfigure(0, weight=1)

        heading = tk.Frame(hero, bg=HERO)
        heading.grid(row=0, column=0, sticky="w")
        self._label(
            heading, text="Youth Vital", size=10, bold=True, color="#e7d9f7"
        ).pack(anchor="w")
        self._label(
            heading, text="Rise & Active", size=28, bold=True, color=CARD
        ).pack(anchor="w")
        self._label(
            heading,
            text=datetime.now().strftime("%A, %d %B"),
            size=10,
            color="#e7d9f7",
        ).pack(anchor="w", pady=(2, 0))
        self._draw_hero_art(hero)

        score_card = self._card(self, PEACH)
        score_card.grid(row=1, column=0, sticky="nsew", padx=(0, 7), pady=(0, 13))
        score_card.columnconfigure(0, weight=1)
        self._label(score_card, text="Movement score", bold=True).grid(
            row=0, column=0, sticky="sw"
        )
        self._label(score_card, textvariable=self.score, size=24, bold=True).grid(
            row=1, column=0, sticky="nw"
        )
        self.score_dial = tk.Canvas(
            score_card,
            width=70,
            height=70,
            bg=PEACH,
            borderwidth=0,
            highlightthickness=0,
        )
        self.score_dial.grid(row=0, column=1, rowspan=2)
        self.score_dial.create_oval(9, 9, 61, 61, outline="#ecbaa0", width=7)
        self.score_arc = self.score_dial.create_arc(
            9, 9, 61, 61, start=90, extent=0, style="arc", outline="#983b45", width=7
        )
        self.score_dial.create_text(
            35, 35, text="%", fill="#873644", font=(FONT, 13, "bold")
        )

        points_card = self._card(self, BLUE_WASH)
        points_card.grid(row=1, column=1, sticky="nsew", padx=(7, 0), pady=(0, 13))
        points_card.columnconfigure(0, weight=1)
        self._label(points_card, text="Vitality points", bold=True, color=TEAL).grid(
            row=0, column=0, sticky="sw"
        )
        self._label(
            points_card, textvariable=self.points, size=24, bold=True, color=TEAL
        ).grid(row=1, column=0, sticky="nw")
        self._label(
            points_card, textvariable=self.cross_status, size=9, color=TEAL
        ).grid(row=2, column=0, sticky="nw", pady=(2, 0))

        self._build_activity_form()
        self._build_break_and_workout()
        self._build_history_and_manage()

        messages = tk.Frame(self, bg=BACKGROUND)
        messages.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        messages.columnconfigure(0, weight=1)
        self.alert_label = tk.Label(
            messages,
            textvariable=self.alert,
            bg=AMBER_WASH,
            fg="#6f4616",
            font=(FONT, 10),
            anchor="w",
            justify="left",
            padx=10,
            pady=4,
        )
        self.alert_label.grid(row=0, column=0, sticky="ew")
        self._label(messages, textvariable=self.feedback, color=MUTED).grid(
            row=1, column=0, sticky="ew", pady=(2, 0)
        )

    @staticmethod
    def _draw_hero_art(parent):
        art = tk.Canvas(
            parent, width=300, height=88, bg=HERO, borderwidth=0, highlightthickness=0
        )
        art.grid(row=0, column=1, sticky="e")
        art.create_oval(154, -18, 298, 126, outline="#725898", width=1)
        art.create_oval(166, -7, 287, 114, outline="#725898", width=1)
        art.create_oval(179, 4, 273, 98, fill="#f9a37e", outline="")
        art.create_arc(187, 12, 265, 90, start=18, extent=147, fill="#ffe6a4", outline="")
        art.create_arc(187, 12, 265, 90, start=196, extent=148, fill="#ffa9b9", outline="")
        art.create_line(128, 48, 128, 70, fill="#f6d88e", width=2)
        art.create_line(117, 59, 139, 59, fill="#f6d88e", width=2)
        art.create_oval(104, 24, 111, 31, fill="#fdaab8", outline="")
        art.create_oval(281, 14, 288, 21, fill="#dce994", outline="")
        art.scale("all", 300, 0, 0.85, 0.85)

    def _build_activity_form(self):
        card = self._card(self)
        card.grid(row=2, column=0, sticky="nsew", padx=(0, 7), pady=(0, 13))
        card.columnconfigure(1, weight=1)

        self._label(card, text="Log movement", size=14, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 6)
        )
        self._label(card, text="Active minutes", color=MUTED).grid(
            row=1, column=0, sticky="w", pady=2
        )
        ttk.Entry(
            card, textvariable=self.active_mins_input, width=10, style="Move.Input.TEntry"
        ).grid(row=1, column=1, sticky="w", padx=(12, 0), pady=2)

        self._label(card, text="Steps walked", color=MUTED).grid(
            row=2, column=0, sticky="w", pady=2
        )
        ttk.Entry(
            card, textvariable=self.steps_input, width=12, style="Move.Input.TEntry"
        ).grid(row=2, column=1, sticky="w", padx=(12, 0), pady=2)

        tk.Checkbutton(
            card,
            text="Completed break (+10 pts & resets sedentary timer)",
            variable=self.break_completed,
            bg=CARD,
            fg=INK,
            activebackground=CARD,
            activeforeground=INK,
            selectcolor=LAVENDER,
            font=(FONT, 9),
        ).grid(row=3, column=0, columnspan=2, sticky="w", pady=(4, 2))

        ttk.Button(
            card,
            text="Log activity",
            command=self._log_activity,
            style="Move.Primary.TButton",
        ).grid(row=4, column=1, sticky="ew", padx=(12, 0), pady=(7, 0))

    def _build_break_and_workout(self):
        extras = tk.Frame(self, bg=BACKGROUND)
        extras.grid(row=2, column=1, sticky="nsew", padx=(7, 0), pady=(0, 13))
        extras.columnconfigure(0, weight=1)
        extras.rowconfigure(1, weight=1)

        break_card = self._card(extras, "#eff9f7")
        break_card.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        break_card.columnconfigure(0, weight=1)
        self._label(break_card, text="Sedentary buster", size=14, bold=True).grid(
            row=0, column=0, sticky="w"
        )
        ttk.Button(
            break_card,
            text="3-Min Desk Break",
            command=self._trigger_break,
            style="Move.Break.TButton",
        ).grid(row=0, column=1, sticky="e")

        workout_card = self._card(extras, LIME)
        workout_card.grid(row=1, column=0, sticky="nsew")
        workout_card.columnconfigure(0, weight=1)
        self._label(workout_card, text="Energy-adaptive workout", size=14, bold=True).grid(
            row=0, column=0, sticky="w"
        )
        ttk.Button(
            workout_card,
            text="Get workout plan",
            command=self._get_workout,
            style="Move.Ideas.TButton",
        ).grid(row=0, column=1, sticky="e")
        self._label(
            workout_card,
            textvariable=self.recommendation,
            color=MUTED,
            wraplength=290,
        ).grid(row=1, column=0, columnspan=2, sticky="ew", pady=(6, 0))

    def _build_history_and_manage(self):
        history = self._card(self)
        history.grid(row=3, column=0, columnspan=2, sticky="nsew")
        history.columnconfigure(0, weight=1)
        history.rowconfigure(1, weight=1)

        header = tk.Frame(history, bg=CARD)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 8))
        self._label(header, text="Today's activity logs", size=15, bold=True).pack(
            side="left"
        )
        tk.Label(
            header,
            textvariable=self.log_count,
            bg=LAVENDER,
            fg=HERO,
            padx=10,
            pady=3,
            font=(FONT, 9, "bold"),
        ).pack(side="right")

        self.logs_canvas = tk.Canvas(
            history,
            bg=CARD,
            height=120,
            highlightthickness=0,
            borderwidth=0,
            takefocus=True,
        )
        self.logs_canvas.grid(row=1, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(
            history, orient="vertical", command=self.logs_canvas.yview
        )
        scrollbar.grid(row=1, column=1, sticky="ns", padx=(8, 0))
        self.logs_canvas.configure(yscrollcommand=scrollbar.set)

        self.log_rows = tk.Frame(self.logs_canvas, bg=CARD)
        rows_window = self.logs_canvas.create_window(
            0, 0, anchor="nw", window=self.log_rows
        )
        self.logs_canvas.bind(
            "<Configure>",
            lambda event: self.logs_canvas.itemconfigure(rows_window, width=event.width),
        )
        self.log_rows.bind(
            "<Configure>",
            lambda event: self.logs_canvas.configure(
                scrollregion=self.logs_canvas.bbox("all")
            ),
        )

        controls = tk.Frame(history, bg=CARD)
        controls.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        self._label(controls, text="Log #", color=MUTED).pack(side="left")
        ttk.Entry(
            controls, textvariable=self.selected_log_idx, width=5, style="Move.Input.TEntry"
        ).pack(side="left", padx=(4, 10))

        self._label(controls, text="New mins", color=MUTED).pack(side="left")
        ttk.Entry(
            controls, textvariable=self.new_mins_input, width=6, style="Move.Input.TEntry"
        ).pack(side="left", padx=(4, 10))

        self._label(controls, text="New steps (opt)", color=MUTED).pack(side="left")
        ttk.Entry(
            controls, textvariable=self.new_steps_input, width=7, style="Move.Input.TEntry"
        ).pack(side="left", padx=(4, 10))

        ttk.Button(
            controls,
            text="Modify",
            command=self._modify_log,
            style="Move.Secondary.TButton",
        ).pack(side="left", padx=(0, 6))
        ttk.Button(
            controls,
            text="Delete",
            command=self._delete_log,
            style="Move.Secondary.TButton",
        ).pack(side="left")

    def _get_logs(self) -> list[dict]:
        # Accesses private log list cleanly via name mangling only when needed for UI display
        return getattr(self.movement, "_MovementModule__activity_logs", [])

    def _refresh_history(self):
        for widget in self.log_rows.winfo_children():
            widget.destroy()

        logs = self._get_logs()
        count = len(logs)
        self.log_count.set(f"{count} {'entry' if count == 1 else 'entries'}")

        if not logs:
            self._label(
                self.log_rows,
                text="No activity logs yet. Log movement above or trigger a 3-min desk break.",
                color=MUTED,
                padx=12,
                pady=10,
            ).pack(fill="x")
            return

        for idx, item in enumerate(logs, start=1):
            row = tk.Frame(
                self.log_rows,
                bg="#f7f2fa",
                padx=10,
                pady=6,
                highlightthickness=1,
                highlightbackground="#eee4f2",
            )
            row.pack(fill="x", pady=(0, 5))
            row.columnconfigure(1, weight=1)

            badge = tk.Label(
                row,
                text=f"#{idx}",
                bg=HERO,
                fg=CARD,
                padx=8,
                pady=3,
                font=(FONT, 9, "bold"),
            )
            badge.grid(row=0, column=0, sticky="w")

            summary = (
                f"{item['minutes']} mins  |  {item['steps']} steps  |  +{item['points']} pts"
                + ("  |  Desk Break" if item.get("break_completed") else "")
            )
            self._label(row, text=summary, bold=True).grid(row=0, column=1, sticky="ew", padx=12)

    def _refresh(self):
        score = self.movement.daily_score
        self.score.set(f"{score:g} / 100")
        self.score_dial.itemconfigure(self.score_arc, extent=-min(score * 3.6, 359.9))
        self.points.set(f"{self.movement.vitality_points} pts")

        shared = self.movement.load_shared_json()
        sleep_q = shared.get("M2_Sleep", {}).get("sleep_quality", 3)
        food_s = shared.get("M1_Fuel", {}).get("nourishment_score", 60.0)
        self.cross_status.set(
            f"Active: {self.movement.active_minutes}m  |  Steps: {self.movement.step_count:,}  |  Sleep Q: {sleep_q}/5  |  Food: {food_s:.0f}"
        )

        self.alert.set(
            f"Sedentary timer: {self.movement.sedentary_minutes} mins sitting"
            + (" — consider a 3-min desk break!" if self.movement.sedentary_minutes >= 45 else "")
        )
        self._refresh_history()

    def _log_activity(self):
        try:
            mins = int(self.active_mins_input.get().strip())
            steps_raw = self.steps_input.get().strip()
            steps = int(steps_raw) if steps_raw else 0
            earned = self.movement.log_entry(
                mins, steps, break_completed=self.break_completed.get()
            )
        except ValueError as err:
            self.feedback.set(f"Invalid input: {err}")
            return

        self.active_mins_input.set("")
        self.steps_input.set("")
        self.break_completed.set(False)
        self.feedback.set(f"Activity logged! Earned +{earned} Vitality Points.")
        self._refresh()

    def _trigger_break(self):
        msg = self.movement.generate_sedentary_break()
        self.feedback.set(msg)
        self._refresh()

    def _get_workout(self):
        self.recommendation.set(self.movement.get_recommendation())

    def _parse_log_index(self) -> int:
        idx = int(self.selected_log_idx.get().strip()) - 1
        logs = self._get_logs()
        if idx < 0 or idx >= len(logs):
            raise IndexError("Log number out of range.")
        return idx

    def _modify_log(self):
        try:
            idx = self._parse_log_index()
            new_mins = int(self.new_mins_input.get().strip())
            steps_txt = self.new_steps_input.get().strip()
            new_steps = int(steps_txt) if steps_txt else None
            self.movement.modify_entry(idx, new_mins, new_steps)
        except (ValueError, IndexError) as err:
            self.feedback.set(f"Could not modify log: {err}")
            return

        self.new_mins_input.set("")
        self.new_steps_input.set("")
        self.feedback.set(f"Updated log #{idx + 1}.")
        self._refresh()

    def _delete_log(self):
        try:
            idx = self._parse_log_index()
            self.movement.delete_entry(idx)
        except (ValueError, IndexError) as err:
            self.feedback.set(f"Could not delete log: {err}")
            return

        self.selected_log_idx.set("")
        self.feedback.set(f"Deleted log #{idx + 1}.")
        self._refresh()


def show_movement_window(movement: MovementModule, parent=None):
    window = tk.Toplevel(parent) if parent is not None else tk.Tk()
    window.title("Youth Vital | Rise & Active")
    if parent is None:
        ttk.Style(window).theme_use("clam")

    window.geometry("1040x845")
    window.minsize(820, 740)
    MovementView(window, movement).pack(fill="both", expand=True)

    if parent is None:
        window.mainloop()
    return window

def launch_from_parent(parent=None, movement: MovementModule | None = None):
    mod = movement if movement is not None else MovementModule()
    return show_movement_window(mod, parent=parent)

def main():
    show_movement_window(MovementModule())


if __name__ == "__main__":
    main()