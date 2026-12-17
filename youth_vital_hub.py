"""Unified Tkinter Dashboard Hub for Youth Vital."""

import tkinter as tk
from tkinter import ttk

from fuel_module import FuelModule
from fuel_ui import show_fuel_window
from movement_module import MovementModule
from movement_ui import show_movement_window
from sleep_module import SleepModule
from sleep_ui import show_sleep_window
from social_module import SocialModule
from social_ui import show_social_window
from theme import (
    BACKGROUND,
    BLUE_WASH,
    CARD,
    HERO,
    LIME,
    PEACH,
    TEAL,
    configure_youth_vital_styles,
    draw_hero_art,
    make_card,
    make_label,
)


class YouthVitalHub(ttk.Frame):
    def __init__(self, parent):
        configure_youth_vital_styles(ttk.Style(parent), "YV")
        super().__init__(parent, padding=22, style="YV.Page.TFrame")
        self.fuel = FuelModule()
        self.sleep = SleepModule()
        self.movement = MovementModule()
        self.social = SocialModule()

        self.vitality_var = tk.StringVar(master=self)
        self.fuel_var = tk.StringVar(master=self)
        self.sleep_var = tk.StringVar(master=self)
        self.movement_var = tk.StringVar(master=self)
        self.social_var = tk.StringVar(master=self)

        self.columnconfigure((0, 1), weight=1, uniform="hub")
        self._build()
        self.refresh_scores()

    def _build(self):
        hero = tk.Frame(self, bg=HERO, padx=23, pady=12)
        hero.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 14))
        hero.columnconfigure(0, weight=1)

        heading = tk.Frame(hero, bg=HERO)
        heading.grid(row=0, column=0, sticky="w")
        make_label(heading, text="YOUTH VITAL", size=10, bold=True, color="#e7d9f7").pack(anchor="w")
        make_label(heading, text="Holistic Health Hub", size=26, bold=True, color=CARD).pack(anchor="w")
        make_label(heading, textvariable=self.vitality_var, size=13, bold=True, color="#ffe6a4").pack(
            anchor="w", pady=(4, 0)
        )
        draw_hero_art(hero, include_leaf=True)

        self._module_tile(
            row=1, col=0, pad=(0, 7), bg=PEACH, title="Module 1: Fuel & Nourish",
            var=self.fuel_var, btn_text="Open Fuel UI",
            command=lambda: self._open_child(show_fuel_window, self.fuel),
        )
        self._module_tile(
            row=1, col=1, pad=(7, 0), bg=BLUE_WASH, title="Module 2: Rest & Reset",
            var=self.sleep_var, btn_text="Open Sleep UI",
            command=lambda: self._open_child(show_sleep_window, self.sleep),
        )
        self._module_tile(
            row=2, col=0, pad=(0, 7), bg=LIME, title="Module 3: Rise & Active",
            var=self.movement_var, btn_text="Open Movement UI",
            command=lambda: self._open_child(show_movement_window, self.movement),
        )
        self._module_tile(
            row=2, col=1, pad=(7, 0), bg=CARD, title="Module 4: Bond & Connect",
            var=self.social_var, btn_text="Open Social UI",
            command=lambda: self._open_child(show_social_window, self.social),
        )

        footer = tk.Frame(self, bg=BACKGROUND)
        footer.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(14, 0))
        ttk.Button(
            footer, text="Refresh Scores & Sync JSON", command=self.refresh_scores, style="YV.Primary.TButton"
        ).pack(side="right")

    def _module_tile(self, *, row, col, pad, bg, title, var, btn_text, command):
        card = make_card(self, bg)
        card.grid(row=row, column=col, sticky="nsew", padx=pad, pady=(0, 12))
        card.columnconfigure(0, weight=1)
        make_label(card, text=title, size=14, bold=True, color=TEAL if bg == BLUE_WASH else "#251c32").grid(
            row=0, column=0, sticky="w"
        )
        make_label(card, textvariable=var, size=18, bold=True, color=TEAL if bg == BLUE_WASH else "#251c32").grid(
            row=1, column=0, sticky="w", pady=(4, 8)
        )
        ttk.Button(card, text=btn_text, command=command, style="YV.Secondary.TButton").grid(
            row=2, column=0, sticky="w"
        )

    def _open_child(self, opener, module):
        win = opener(module, parent=self.winfo_toplevel())
        win.bind("<Destroy>", lambda _e: self.after(50, self.refresh_scores))

    def refresh_scores(self):
        for mod in (self.fuel, self.sleep, self.movement, self.social):
            mod.save_to_json()
        f = self.fuel.daily_score
        s = self.sleep.daily_score
        m = self.movement.daily_score
        c = self.social.daily_score
        vitality = round((f * 0.25) + (s * 0.25) + (m * 0.25) + (c * 0.25), 2)

        self.vitality_var.set(f"Overall Vitality Score: {vitality:5.1f} / 100")
        self.fuel_var.set(f"{f:5.1f} / 100")
        self.sleep_var.set(f"{s:5.1f} / 100")
        self.movement_var.set(f"{m:5.1f} / 100  |  {self.movement.vitality_points} pts")
        self.social_var.set(f"{c:5.1f} / 100")


def main():
    root = tk.Tk()
    root.title("Youth Vital | Holistic Health Hub")
    root.geometry("980x700")
    root.minsize(780, 620)
    YouthVitalHub(root).pack(fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()