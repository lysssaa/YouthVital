"""Tkinter view for Youth Vital Module 1."""

from datetime import datetime
import tkinter as tk
from tkinter import ttk

from fuel_module import FuelModule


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
PREP_TIMES = {"Under 5 minutes": 4, "10 minutes": 10, "20 minutes": 20}


class FuelView(ttk.Frame):
    def __init__(self, parent, fuel: FuelModule):
        self._configure_styles(ttk.Style(parent))
        super().__init__(parent, padding=22, style="Fuel.Page.TFrame")
        self.fuel = fuel
        self.food_name = tk.StringVar(master=self)
        self.category = tk.StringVar(master=self, value=fuel.WHOLE_FOODS)
        self.eaten_at = tk.StringVar(master=self, value=datetime.now().strftime("%H:%M"))
        self.water_amount = tk.StringVar(master=self)
        self.prep_time = tk.StringVar(master=self, value=next(iter(PREP_TIMES)))
        self.score = tk.StringVar(master=self)
        self.water_total = tk.StringVar(master=self)
        self.feedback = tk.StringVar(master=self)
        self.alert = tk.StringVar(master=self, value=fuel.predict_energy_crash())
        self.recommendation = tk.StringVar(master=self)
        self.meal_count = tk.StringVar(master=self)

        self.columnconfigure((0, 1), weight=1, uniform="fuel")
        self.rowconfigure(3, weight=1)
        self._build()
        self._refresh()

    @staticmethod
    def _configure_styles(style):
        style.configure("Fuel.Page.TFrame", background=BACKGROUND)
        style.configure(
            "Fuel.Input.TEntry", padding=(9, 7), fieldbackground=CARD,
            foreground=INK, bordercolor=LINE, lightcolor=CARD, darkcolor=CARD
        )
        style.configure(
            "Fuel.Input.TCombobox", padding=(9, 7), fieldbackground=CARD,
            foreground=INK, background=LAVENDER, bordercolor=LINE,
            lightcolor=CARD, darkcolor=CARD, arrowcolor=INK
        )
        style.map(
            "Fuel.Input.TCombobox", fieldbackground=[("readonly", CARD)],
            foreground=[("readonly", INK)], selectbackground=[("readonly", CARD)],
            selectforeground=[("readonly", INK)]
        )

        for name, background, foreground, hover in (
            ("Fuel.Primary.TButton", PLUM, CARD, "#503176"),
            ("Fuel.Water.TButton", "#c7ebe5", TEAL, "#addfd7"),
            ("Fuel.Ideas.TButton", "#dce994", "#354407", "#cedf73"),
        ):
            style.configure(
                name, background=background, foreground=foreground,
                bordercolor=background, lightcolor=background, darkcolor=background,
                padding=(13, 8), font=(FONT, 10, "bold")
            )
            style.map(
                name, background=[("pressed", hover), ("active", hover)],
                bordercolor=[("focus", "#8d6db2")]
            )

    @staticmethod
    def _label(parent, *, size=10, bold=False, color=INK, **options):
        weight = "bold" if bold else "normal"
        return tk.Label(
            parent, bg=parent.cget("background"), fg=color,
            font=(FONT, size, weight), anchor="w", justify="left", **options
        )

    @staticmethod
    def _card(parent, color=CARD):
        return tk.Frame(
            parent, bg=color, padx=17, pady=12, highlightthickness=1,
            highlightbackground=LINE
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
            heading, text="Fuel & Nourish", size=28, bold=True, color=CARD
        ).pack(anchor="w")
        self._label(
            heading, text=datetime.now().strftime("%A, %d %B"), size=10, color="#e7d9f7"
        ).pack(anchor="w", pady=(2, 0))
        self._draw_hero_art(hero)

        nourish = self._card(self, PEACH)
        nourish.grid(row=1, column=0, sticky="nsew", padx=(0, 7), pady=(0, 13))
        nourish.columnconfigure(0, weight=1)
        self._label(nourish, text="Nourishment score", bold=True).grid(
            row=0, column=0, sticky="sw"
        )
        self._label(nourish, textvariable=self.score, size=24, bold=True).grid(
            row=1, column=0, sticky="nw"
        )
        self.score_dial = tk.Canvas(
            nourish, width=70, height=70, bg=PEACH, borderwidth=0, highlightthickness=0
        )
        self.score_dial.grid(row=0, column=1, rowspan=2)
        self.score_dial.create_oval(9, 9, 61, 61, outline="#ecbaa0", width=7)
        self.score_arc = self.score_dial.create_arc(
            9, 9, 61, 61, start=90, extent=0, style="arc", outline="#983b45", width=7
        )
        self.score_dial.create_text(35, 35, text="%", fill="#873644", font=(FONT, 13, "bold"))

        hydration = self._card(self, BLUE_WASH)
        hydration.grid(row=1, column=1, sticky="nsew", padx=(7, 0), pady=(0, 13))
        hydration.columnconfigure(0, weight=1)
        self._label(hydration, text="Water today", bold=True, color=TEAL).grid(
            row=0, column=0, sticky="sw"
        )
        self._label(
            hydration, textvariable=self.water_total, size=24, bold=True, color=TEAL
        ).grid(row=1, column=0, sticky="nw")

        water_art = tk.Canvas(
            hydration, width=70, height=70, bg=BLUE_WASH, borderwidth=0, highlightthickness=0
        )
        water_art.grid(row=0, column=1, rowspan=2)
        water_art.create_oval(4, 4, 66, 66, fill="#bce5de", outline="")
        water_art.create_polygon(
            35, 13, 45, 27, 52, 40, 47, 52, 35, 58, 23, 52, 18, 40, 25, 27,
            smooth=True, fill=TEAL, outline=""
        )
        water_art.create_arc(
            23, 30, 42, 51, start=178, extent=80, style="arc", outline="#bce5de", width=2
        )

        self._build_meal_form()
        self._build_water_and_ideas()
        self._build_history()

        messages = tk.Frame(self, bg=BACKGROUND)
        messages.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        messages.columnconfigure(0, weight=1)
        self.alert_label = tk.Label(
            messages, textvariable=self.alert, bg=AMBER_WASH, fg="#6f4616",
            font=(FONT, 10), anchor="w", justify="left", padx=10, pady=4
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
        art.create_oval(221, 46, 232, 57, fill="#fff7db", outline="")
        art.create_line(226, 51, 243, 19, fill="#f9a37e", width=2)
        art.create_line(226, 51, 211, 81, fill="#f9a37e", width=2)
        art.create_polygon(
            154, 24, 167, 1, 184, 3, 177, 19, 163, 30,
            smooth=True, fill="#dce994", outline=""
        )
        art.create_line(128, 48, 128, 70, fill="#f6d88e", width=2)
        art.create_line(117, 59, 139, 59, fill="#f6d88e", width=2)
        art.create_oval(104, 24, 111, 31, fill="#fdaab8", outline="")
        art.create_oval(281, 14, 288, 21, fill="#dce994", outline="")
        art.scale("all", 300, 0, 0.85, 0.85)

    def _build_meal_form(self):
        meals = self._card(self)
        meals.grid(row=2, column=0, sticky="nsew", padx=(0, 7), pady=(0, 13))
        meals.columnconfigure(1, weight=1)
        self._label(meals, text="Log a meal", size=14, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 6)
        )
        for row, title in enumerate(("Food / drink", "Category", "Time (HH:MM)"), 1):
            self._label(meals, text=title, color=MUTED).grid(
                row=row, column=0, sticky="w", pady=2
            )

        ttk.Entry(meals, textvariable=self.food_name, style="Fuel.Input.TEntry").grid(
            row=1, column=1, sticky="ew", padx=(12, 0), pady=2
        )
        ttk.Combobox(
            meals, textvariable=self.category, values=self.fuel.CATEGORIES,
            state="readonly", width=24, style="Fuel.Input.TCombobox"
        ).grid(row=2, column=1, sticky="ew", padx=(12, 0), pady=2)
        ttk.Entry(
            meals, textvariable=self.eaten_at, width=10, style="Fuel.Input.TEntry"
        ).grid(row=3, column=1, sticky="w", padx=(12, 0), pady=2)
        ttk.Button(
            meals, text="Log meal", command=self._log_meal, style="Fuel.Primary.TButton"
        ).grid(row=4, column=1, sticky="ew", padx=(12, 0), pady=(7, 0))

    def _build_water_and_ideas(self):
        extras = tk.Frame(self, bg=BACKGROUND)
        extras.grid(row=2, column=1, sticky="nsew", padx=(7, 0), pady=(0, 13))
        extras.columnconfigure(0, weight=1)
        extras.rowconfigure(1, weight=1)

        water = self._card(extras, "#eff9f7")
        water.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        water.columnconfigure(1, weight=1)
        self._label(water, text="Log water", size=14, bold=True).grid(
            row=0, column=0, columnspan=3, sticky="w", pady=(0, 5)
        )
        self._label(water, text="Amount (mL)", color=MUTED).grid(row=1, column=0, sticky="w")
        ttk.Entry(
            water, textvariable=self.water_amount, width=7, style="Fuel.Input.TEntry"
        ).grid(row=1, column=1, sticky="ew", padx=9)
        ttk.Button(
            water, text="Add water", command=self._log_water, style="Fuel.Water.TButton"
        ).grid(row=1, column=2, sticky="e")

        ideas = self._card(extras, LIME)
        ideas.grid(row=1, column=0, sticky="nsew")
        ideas.columnconfigure(0, weight=1)
        self._label(ideas, text="Meal ideas", size=14, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 5)
        )
        ttk.Combobox(
            ideas, textvariable=self.prep_time, values=tuple(PREP_TIMES),
            state="readonly", width=16, style="Fuel.Input.TCombobox"
        ).grid(row=1, column=0, sticky="ew", padx=(0, 9))
        ttk.Button(
            ideas, text="Suggest meal", command=self._suggest_meal,
            style="Fuel.Ideas.TButton"
        ).grid(row=1, column=1, sticky="e")
        self._label(
            ideas, textvariable=self.recommendation, color=MUTED, wraplength=285
        ).grid(row=2, column=0, columnspan=2, sticky="ew", pady=(4, 0))

    def _build_history(self):
        history = self._card(self)
        history.grid(row=3, column=0, columnspan=2, sticky="nsew")
        history.columnconfigure(0, weight=1)
        history.rowconfigure(1, weight=1)

        header = tk.Frame(history, bg=CARD)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 8))
        self._label(header, text="Today's meals", size=15, bold=True).pack(side="left")
        tk.Label(
            header, textvariable=self.meal_count, bg=LAVENDER, fg=HERO,
            padx=10, pady=3, font=(FONT, 9, "bold")
        ).pack(side="right")

        self.meals_canvas = tk.Canvas(
            history, bg=CARD, height=144, highlightthickness=0,
            borderwidth=0, takefocus=True
        )
        self.meals_canvas.grid(row=1, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(
            history, orient="vertical", command=self.meals_canvas.yview
        )
        scrollbar.grid(row=1, column=1, sticky="ns", padx=(8, 0))
        self.meals_canvas.configure(yscrollcommand=scrollbar.set)

        self.meal_rows = tk.Frame(self.meals_canvas, bg=CARD)
        rows_window = self.meals_canvas.create_window(
            0, 0, anchor="nw", window=self.meal_rows
        )
        self.meals_canvas.bind(
            "<Configure>",
            lambda event: self.meals_canvas.itemconfigure(rows_window, width=event.width)
        )
        self.meal_rows.bind(
            "<Configure>",
            lambda event: self.meals_canvas.configure(
                scrollregion=self.meals_canvas.bbox("all")
            )
        )
        self._bind_meal_scroll(self.meals_canvas)
        self._bind_meal_scroll(self.meal_rows)
        self.meals_canvas.bind(
            "<Down>", lambda event: self.meals_canvas.yview_scroll(1, "units")
        )
        self.meals_canvas.bind(
            "<Up>", lambda event: self.meals_canvas.yview_scroll(-1, "units")
        )

    def _bind_meal_scroll(self, widget):
        widget.bind(
            "<MouseWheel>",
            lambda event: self.meals_canvas.yview_scroll(
                -1 if event.delta > 0 else 1, "units"
            )
        )
        widget.bind(
            "<Button-4>", lambda event: self.meals_canvas.yview_scroll(-1, "units")
        )
        widget.bind(
            "<Button-5>", lambda event: self.meals_canvas.yview_scroll(1, "units")
        )

    def _refresh_history(self):
        for widget in self.meal_rows.winfo_children():
            widget.destroy()

        meals = sorted(
            self.fuel.todays_meals, key=lambda entry: entry.eaten_at, reverse=True
        )
        count = len(meals)
        self.meal_count.set(f"{count} {'meal' if count == 1 else 'meals'}")

        if not meals:
            empty = self._label(
                self.meal_rows,
                text="No meals logged today. Add your first meal above.",
                color=MUTED, padx=12, pady=10
            )
            empty.pack(fill="x")
            self._bind_meal_scroll(empty)
            return

        category_colors = {
            self.fuel.WHOLE_FOODS: ("#deefd8", "#2b5427"),
            self.fuel.ULTRA_PROCESSED: ("#eee6fb", "#52397a"),
            self.fuel.SUGARY_DRINKS: ("#ffe1e3", "#812c43"),
            self.fuel.SIMPLE_CARBS: ("#ffe9ca", "#76430a"),
        }

        for meal in meals:
            background, foreground = category_colors.get(meal.category, (LAVENDER, HERO))
            row = tk.Frame(
                self.meal_rows, bg="#f7f2fa", padx=10, pady=7,
                highlightthickness=1, highlightbackground="#eee4f2"
            )
            row.pack(fill="x", pady=(0, 6))
            row.columnconfigure(1, weight=1)

            time = tk.Label(
                row, text=meal.eaten_at.strftime("%H:%M"), bg=HERO, fg=CARD,
                padx=9, pady=4, font=(FONT, 10, "bold")
            )
            time.grid(row=0, column=0, sticky="w")

            food = self._label(row, text=meal.food_name, bold=True, wraplength=290)
            food.grid(row=0, column=1, sticky="ew", padx=13)

            category = tk.Label(
                row, text=meal.category, bg=background, fg=foreground,
                padx=10, pady=3, font=(FONT, 9, "bold")
            )
            category.grid(row=0, column=2, sticky="e")

            for widget in (row, time, food, category):
                self._bind_meal_scroll(widget)

    def _refresh(self):
        score = self.fuel.daily_score
        self.score.set(f"{score:g} / 100")
        self.score_dial.itemconfigure(self.score_arc, extent=-min(score * 3.6, 359.9))
        self.water_total.set(f"{self.fuel.water_intake_ml:,} mL")

        if self.alert.get():
            self.alert_label.grid()
        else:
            self.alert_label.grid_remove()

        self._refresh_history()

    def _log_meal(self):
        try:
            meal_time = datetime.strptime(self.eaten_at.get().strip(), "%H:%M").time()
        except ValueError:
            self.feedback.set("Enter a valid 24-hour time, for example 13:30.")
            return

        try:
            self.fuel.log_entry(
                self.food_name.get(), self.category.get(),
                datetime.combine(datetime.today(), meal_time)
            )
        except (ValueError, OSError) as error:
            self.feedback.set(str(error))
            return

        self.food_name.set("")
        self.feedback.set("Meal saved.")
        self.alert.set(self.fuel.predict_energy_crash())
        self._refresh()

    def _log_water(self):
        amount = self.water_amount.get().strip()
        if not amount.isascii() or not amount.isdecimal() or len(amount) > 9:
            self.feedback.set("Enter a positive whole number of millilitres.")
            return

        try:
            self.fuel.log_water(int(amount))
        except (ValueError, OSError) as error:
            self.feedback.set(str(error))
            return

        self.water_amount.set("")
        self.feedback.set("Water entry saved.")
        self._refresh()

    def _suggest_meal(self):
        self.recommendation.set(self.fuel.get_recommendation(PREP_TIMES[self.prep_time.get()]))


def show_fuel_window(fuel: FuelModule, parent=None):
    window = tk.Toplevel(parent) if parent is not None else tk.Tk()
    window.title("Youth Vital | Fuel & Nourish")
    if parent is None:
        ttk.Style(window).theme_use("clam")

    window.geometry("1040x845")
    window.minsize(820, 740)
    FuelView(window, fuel).pack(fill="both", expand=True)

    if parent is None:
        window.mainloop()
    return window


def main():
    show_fuel_window(FuelModule())


if __name__ == "__main__":
    main()