"""Tkinter view for Youth Vital Module 2 (Rest & Reset)."""

from datetime import datetime
import tkinter as tk
from tkinter import ttk

from sleep_module import SleepModule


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


class SleepView(ttk.Frame):
    def __init__(self, parent, sleep_mod: SleepModule):
        self._configure_styles(ttk.Style(parent))
        super().__init__(parent, padding=22, style="Sleep.Page.TFrame")
        self.sleep = sleep_mod

        self.hours_input = tk.StringVar(master=self)
        self.quality_input = tk.StringVar(master=self, value="3")
        self.screen_free_input = tk.StringVar(master=self, value="30")
        self.selected_log_idx = tk.StringVar(master=self)
        self.new_hrs_input = tk.StringVar(master=self)
        self.new_quality_input = tk.StringVar(master=self)
        self.offline_routine = tk.BooleanVar(master=self, value=True)

        self.score = tk.StringVar(master=self)
        self.debt = tk.StringVar(master=self)
        self.sleep_meta = tk.StringVar(master=self)
        self.recommendation = tk.StringVar(master=self)
        self.log_count = tk.StringVar(master=self)
        self.alert = tk.StringVar(master=self)
        self.feedback = tk.StringVar(master=self)

        self.columnconfigure((0, 1), weight=1, uniform="sleep")
        self.rowconfigure(3, weight=1)
        self._build()
        self._refresh()

    @staticmethod
    def _configure_styles(style):
        style.configure("Sleep.Page.TFrame", background=BACKGROUND)
        style.configure(
            "Sleep.Input.TEntry",
            padding=(9, 7),
            fieldbackground=CARD,
            foreground=INK,
            bordercolor=LINE,
            lightcolor=CARD,
            darkcolor=CARD,
        )
        style.configure(
            "Sleep.Input.TCombobox",
            padding=(9, 7),
            fieldbackground=CARD,
            foreground=INK,
            background=LAVENDER,
            bordercolor=LINE,
            lightcolor=CARD,
            darkcolor=CARD,
            arrowcolor=INK,
        )
        style.map(
            "Sleep.Input.TCombobox",
            fieldbackground=[("readonly", CARD)],
            foreground=[("readonly", INK)],
            selectbackground=[("readonly", CARD)],
            selectforeground=[("readonly", INK)],
        )

        for name, background, foreground, hover in (
            ("Sleep.Primary.TButton", PLUM, CARD, "#503176"),
            ("Sleep.Curfew.TButton", "#c7ebe5", TEAL, "#addfd7"),
            ("Sleep.Ideas.TButton", "#dce994", "#354407", "#cedf73"),
            ("Sleep.Secondary.TButton", LAVENDER, HERO, "#dfd2f7"),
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
            heading, text="Rest & Reset", size=28, bold=True, color=CARD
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
        self._label(score_card, text="Sleep score", bold=True).grid(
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

        debt_card = self._card(self, BLUE_WASH)
        debt_card.grid(row=1, column=1, sticky="nsew", padx=(7, 0), pady=(0, 13))
        debt_card.columnconfigure(0, weight=1)
        self._label(debt_card, text="Cumulative sleep debt", bold=True, color=TEAL).grid(
            row=0, column=0, sticky="sw"
        )
        self._label(
            debt_card, textvariable=self.debt, size=24, bold=True, color=TEAL
        ).grid(row=1, column=0, sticky="nw")
        self._label(
            debt_card, textvariable=self.sleep_meta, size=9, color=TEAL
        ).grid(row=2, column=0, sticky="nw", pady=(2, 0))

        self._build_sleep_form()
        self._build_curfew_and_winddown()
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

    def _build_sleep_form(self):
        card = self._card(self)
        card.grid(row=2, column=0, sticky="nsew", padx=(0, 7), pady=(0, 13))
        card.columnconfigure(1, weight=1)

        self._label(card, text="Log sleep & curfew", size=14, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 6)
        )

        self._label(card, text="Hours slept (0-24)", color=MUTED).grid(
            row=1, column=0, sticky="w", pady=2
        )
        ttk.Entry(
            card, textvariable=self.hours_input, width=10, style="Sleep.Input.TEntry"
        ).grid(row=1, column=1, sticky="w", padx=(12, 0), pady=2)

        self._label(card, text="Quality (1-5)", color=MUTED).grid(
            row=2, column=0, sticky="w", pady=2
        )
        ttk.Combobox(
            card,
            textvariable=self.quality_input,
            values=("1", "2", "3", "4", "5"),
            state="readonly",
            width=8,
            style="Sleep.Input.TCombobox",
        ).grid(row=2, column=1, sticky="w", padx=(12, 0), pady=2)

        self._label(card, text="Screen-free buffer (mins)", color=MUTED).grid(
            row=3, column=0, sticky="w", pady=2
        )
        ttk.Entry(
            card,
            textvariable=self.screen_free_input,
            width=10,
            style="Sleep.Input.TEntry",
        ).grid(row=3, column=1, sticky="w", padx=(12, 0), pady=2)

        ttk.Button(
            card,
            text="Log sleep",
            command=self._log_sleep,
            style="Sleep.Primary.TButton",
        ).grid(row=4, column=1, sticky="ew", padx=(12, 0), pady=(7, 0))

    def _build_curfew_and_winddown(self):
        extras = tk.Frame(self, bg=BACKGROUND)
        extras.grid(row=2, column=1, sticky="nsew", padx=(7, 0), pady=(0, 13))
        extras.columnconfigure(0, weight=1)
        extras.rowconfigure(1, weight=1)

        curfew_card = self._card(extras, "#eff9f7")
        curfew_card.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        curfew_card.columnconfigure(0, weight=1)
        self._label(curfew_card, text="Screen-free curfew", size=14, bold=True).grid(
            row=0, column=0, sticky="w"
        )
        ttk.Button(
            curfew_card,
            text="Check compliance",
            command=self._check_curfew,
            style="Sleep.Curfew.TButton",
        ).grid(row=0, column=1, sticky="e")

        wind_card = self._card(extras, LIME)
        wind_card.grid(row=1, column=0, sticky="nsew")
        wind_card.columnconfigure(0, weight=1)
        self._label(wind_card, text="Wind-down coach", size=14, bold=True).grid(
            row=0, column=0, sticky="w"
        )
        ttk.Button(
            wind_card,
            text="Get routine",
            command=self._get_routine,
            style="Sleep.Ideas.TButton",
        ).grid(row=0, column=1, sticky="e")

        tk.Checkbutton(
            wind_card,
            text="5-min offline activity (uncheck for bedtime reminder)",
            variable=self.offline_routine,
            bg=LIME,
            fg=INK,
            activebackground=LIME,
            activeforeground=INK,
            selectcolor=CARD,
            font=(FONT, 9),
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(4, 0))

        self._label(
            wind_card,
            textvariable=self.recommendation,
            color=MUTED,
            wraplength=290,
        ).grid(row=2, column=0, columnspan=2, sticky="ew", pady=(4, 0))

    def _build_history_and_manage(self):
        history = self._card(self)
        history.grid(row=3, column=0, columnspan=2, sticky="nsew")
        history.columnconfigure(0, weight=1)
        history.rowconfigure(1, weight=1)

        header = tk.Frame(history, bg=CARD)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 8))
        self._label(header, text="Sleep records", size=15, bold=True).pack(side="left")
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

        self._label(controls, text="Record #", color=MUTED).pack(side="left")
        ttk.Entry(
            controls, textvariable=self.selected_log_idx, width=5, style="Sleep.Input.TEntry"
        ).pack(side="left", padx=(4, 10))

        self._label(controls, text="New hrs", color=MUTED).pack(side="left")
        ttk.Entry(
            controls, textvariable=self.new_hrs_input, width=6, style="Sleep.Input.TEntry"
        ).pack(side="left", padx=(4, 10))

        self._label(controls, text="New qual (1-5)", color=MUTED).pack(side="left")
        ttk.Entry(
            controls, textvariable=self.new_quality_input, width=6, style="Sleep.Input.TEntry"
        ).pack(side="left", padx=(4, 10))

        ttk.Button(
            controls,
            text="Modify",
            command=self._modify_record,
            style="Sleep.Secondary.TButton",
        ).pack(side="left", padx=(0, 6))
        ttk.Button(
            controls,
            text="Delete",
            command=self._delete_record,
            style="Sleep.Secondary.TButton",
        ).pack(side="left")

    def _get_logs(self) -> list[dict]:
        return getattr(self.sleep, "_SleepModule__sleep_logs", [])

    def _refresh_history(self):
        for widget in self.log_rows.winfo_children():
            widget.destroy()

        logs = self._get_logs()
        count = len(logs)
        self.log_count.set(f"{count} {'record' if count == 1 else 'records'}")

        if not logs:
            self._label(
                self.log_rows,
                text="No sleep records yet. Log sleep hours and quality above.",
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
                f"{item['hours']} hrs  |  Quality: {item['quality']}/5  |  "
                f"Screen-free: {item['screen_free_mins']}m  |  Debt: +{item['debt']}h"
            )
            self._label(row, text=summary, bold=True).grid(
                row=0, column=1, sticky="ew", padx=12
            )

    def _refresh(self):
        score = self.sleep.daily_score
        self.score.set(f"{score:g} / 100")
        self.score_dial.itemconfigure(self.score_arc, extent=-min(score * 3.6, 359.9))

        debt_hrs = getattr(self.sleep, "_SleepModule__cumulative_sleep_debt", 0.0)
        target_bed = getattr(self.sleep, "_SleepModule__target_bedtime", "23:00")
        last_hrs = getattr(self.sleep, "_SleepModule__actual_sleep_hrs", 0.0)
        last_qual = getattr(self.sleep, "_SleepModule__sleep_quality", 0)
        self.debt.set(f"{debt_hrs:g} hrs")
        self.sleep_meta.set(
            f"Target bed: {target_bed}  |  Last sleep: {last_hrs:g}h  |  Quality: {last_qual}/5"
        )
        self.alert.set(self.sleep.check_curfew_compliance())
        self._refresh_history()

    def _log_sleep(self):
        try:
            hrs = float(self.hours_input.get().strip())
            qual = int(self.quality_input.get().strip())
            buf = int(self.screen_free_input.get().strip())
            self.sleep.log_entry(hrs, qual, buf)
        except ValueError as err:
            self.feedback.set(f"Invalid input: {err}")
            return

        self.hours_input.set("")
        self.feedback.set("Sleep entry saved and synced.")
        self._refresh()

    def _check_curfew(self):
        status = self.sleep.check_curfew_compliance()
        self.alert.set(status)
        self.feedback.set(status)

    def _get_routine(self):
        self.recommendation.set(self.sleep.get_recommendation(self.offline_routine.get()))

    def _parse_record_index(self) -> int:
        idx = int(self.selected_log_idx.get().strip()) - 1
        logs = self._get_logs()
        if idx < 0 or idx >= len(logs):
            raise IndexError("Record number out of range.")
        return idx

    def _modify_record(self):
        try:
            idx = self._parse_record_index()
            new_hrs = float(self.new_hrs_input.get().strip())
            new_qual = int(self.new_quality_input.get().strip())
            self.sleep.modify_entry(idx, new_hrs, new_qual)
        except (ValueError, IndexError) as err:
            self.feedback.set(f"Could not modify record: {err}")
            return

        self.new_hrs_input.set("")
        self.new_quality_input.set("")
        self.feedback.set(f"Updated record #{idx + 1}.")
        self._refresh()

    def _delete_record(self):
        try:
            idx = self._parse_record_index()
            self.sleep.delete_entry(idx)
        except (ValueError, IndexError) as err:
            self.feedback.set(f"Could not delete record: {err}")
            return

        self.selected_log_idx.set("")
        self.feedback.set(f"Deleted record #{idx + 1}.")
        self._refresh()


def show_sleep_window(sleep_mod: SleepModule, parent=None):
    window = tk.Toplevel(parent) if parent is not None else tk.Tk()
    window.title("Youth Vital | Rest & Reset")
    if parent is None:
        ttk.Style(window).theme_use("clam")

    window.geometry("1040x845")
    window.minsize(820, 740)
    SleepView(window, sleep_mod).pack(fill="both", expand=True)

    if parent is None:
        window.mainloop()
    return window


def main():
    show_sleep_window(SleepModule())


if __name__ == "__main__":
    main()