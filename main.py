"""Youth Vital entry point with shared UI theme, member login/demo, and dashboard."""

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


MEMBER_ROLES = {
    "jianhao": ("103616", "Chan Jian Hao", "Module 1: Fuel & Nourish (Food)"),
    "intan": ("108092", "Intan Nazurah binti Azamri", "Module 2: Rest & Reset (Sleep)"),
    "ellyssa": ("109721", "Ellyssa Annte Lim", "Module 3: Rise & Active (Movement)"),
    "noor": ("111320", "Noor Illham bin Abdullah", "Module 4: Bond & Connect (Social)"),
    "member4": ("111320", "Noor Illham bin Abdullah", "Module 4: Bond & Connect (Social)"),
}


class UserProfile:
    def __init__(self, user_id: str, username: str, assigned_module: str = "All Modules"):
        self.__user_id = user_id
        self.__username = username
        self.__assigned_module = assigned_module

    @property
    def user_id(self) -> str:
        return self.__user_id

    @property
    def username(self) -> str:
        return self.__username

    @property
    def assigned_module(self) -> str:
        return self.__assigned_module


class VitalDashboardApp:
    def __init__(self, root: tk.Tk, user: UserProfile, on_logout=None):
        self.root = root
        self.__user = user
        self.on_logout = on_logout
        self._child_windows: list[tk.Toplevel] = []
        self.__modules = {
            "1": FuelModule(),
            "2": SleepModule(),
            "3": MovementModule(),
            "4": SocialModule(),
        }

        configure_youth_vital_styles(ttk.Style(self.root), "YV")
        self.container = ttk.Frame(self.root, padding=22, style="YV.Page.TFrame")
        self.container.pack(fill="both", expand=True)
        self.container.columnconfigure((0, 1), weight=1, uniform="dash")

        self.vitality_var = tk.StringVar(master=self.container)
        self.score_vars = {
            "1": tk.StringVar(master=self.container),
            "2": tk.StringVar(master=self.container),
            "3": tk.StringVar(master=self.container),
            "4": tk.StringVar(master=self.container),
        }

        self._build_dashboard()
        self.sync_all_json()
        self.refresh_dashboard()

    def calculate_vitality_score(self) -> float:
        f = self.__modules["1"].daily_score
        s = self.__modules["2"].daily_score
        m = self.__modules["3"].daily_score
        c = self.__modules["4"].daily_score
        return round((f * 0.25) + (s * 0.25) + (m * 0.25) + (c * 0.25), 2)

    def sync_all_json(self):
        for mod in self.__modules.values():
            mod.save_to_json()

    def _build_dashboard(self):
        hero = tk.Frame(self.container, bg=HERO, padx=23, pady=12)
        hero.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 14))
        hero.columnconfigure(0, weight=1)

        heading = tk.Frame(hero, bg=HERO)
        heading.grid(row=0, column=0, sticky="w")
        make_label(
            heading,
            text=f"LOGGED IN: {self.__user.username.upper()} ({self.__user.user_id})  •  {self.__user.assigned_module}",
            size=10,
            bold=True,
            color="#e7d9f7",
        ).pack(anchor="w")
        make_label(
            heading, text="Youth Vital Dashboard", size=26, bold=True, color=CARD
        ).pack(anchor="w")
        make_label(
            heading, textvariable=self.vitality_var, size=13, bold=True, color="#ffe6a4"
        ).pack(anchor="w", pady=(4, 0))
        draw_hero_art(hero, include_leaf=True)

        module_cards = [
            ("1", "Module 1: Fuel & Nourish — Chan Jian Hao (103616)", PEACH, "Open Fuel UI", show_fuel_window),
            ("2", "Module 2: Rest & Reset — Intan Nazurah (108092)", BLUE_WASH, "Open Sleep UI", show_sleep_window),
            ("3", "Module 3: Rise & Active — Ellyssa Annte Lim (109721)", LIME, "Open Movement UI", show_movement_window),
            ("4", "Module 4: Bond & Connect — Noor Illham (111320)", CARD, "Open Social UI", show_social_window),
        ]

        for idx, (mod_key, title, bg, btn_text, opener) in enumerate(module_cards):
            row = 1 + (idx // 2)
            col = idx % 2
            pad = (0, 7) if col == 0 else (7, 0)
            card = make_card(self.container, bg)
            card.grid(row=row, column=col, sticky="nsew", padx=pad, pady=(0, 12))
            card.columnconfigure(0, weight=1)

            fg = TEAL if bg == BLUE_WASH else "#251c32"
            make_label(card, text=title, size=12, bold=True, color=fg).grid(
                row=0, column=0, sticky="w"
            )
            make_label(
                card, textvariable=self.score_vars[mod_key], size=18, bold=True, color=fg
            ).grid(row=1, column=0, sticky="w", pady=(4, 8))
            ttk.Button(
                card,
                text=btn_text,
                command=lambda m=self.__modules[mod_key], fn=opener: self._open_module(fn, m),
                style="YV.Secondary.TButton",
            ).grid(row=2, column=0, sticky="w")

        footer = tk.Frame(self.container, bg=BACKGROUND)
        footer.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        ttk.Button(
            footer,
            text="Save & Exit",
            command=self._save_and_exit,
            style="YV.Secondary.TButton",
        ).pack(side="right")
        ttk.Button(
            footer,
            text="Log Out",
            command=self._log_out,
            style="YV.Secondary.TButton",
        ).pack(side="right", padx=(0, 8))
        ttk.Button(
            footer,
            text="Refresh & Sync JSON",
            command=self.refresh_dashboard,
            style="YV.Primary.TButton",
        ).pack(side="right", padx=(0, 8))

    def _open_module(self, opener, module):
        win = opener(module, parent=self.root)
        self._child_windows.append(win)
        win.bind(
            "<Destroy>",
            lambda _event, w=win: (
                self._child_windows.remove(w) if w in self._child_windows else None,
                self.root.after(50, self.refresh_dashboard),
            ),
        )

    def _close_child_windows(self):
        for win in list(self._child_windows):
            if win.winfo_exists():
                win.destroy()
        self._child_windows.clear()

    def refresh_dashboard(self):
        if not self.container.winfo_exists():
            return
        self.sync_all_json()
        v_score = self.calculate_vitality_score()
        pts = self.__modules["3"].vitality_points
        self.vitality_var.set(f"Overall Vitality Score: {v_score:5.1f} / 100  |  Vitality Pts: {pts}")
        self.score_vars["1"].set(f"{self.__modules['1'].daily_score:5.1f} / 100")
        self.score_vars["2"].set(f"{self.__modules['2'].daily_score:5.1f} / 100")
        self.score_vars["3"].set(f"{self.__modules['3'].daily_score:5.1f} / 100")
        self.score_vars["4"].set(f"{self.__modules['4'].daily_score:5.1f} / 100")

    def _log_out(self):
        self.sync_all_json()
        self._close_child_windows()
        if self.on_logout:
            self.on_logout()

    def _save_and_exit(self):
        self.sync_all_json()
        self._close_child_windows()
        self.root.destroy()


class LoginScreen(ttk.Frame):
    """First screen shown on launch: supports member login or Quick Demo."""

    def __init__(self, root: tk.Tk, on_login):
        configure_youth_vital_styles(ttk.Style(root), "YV")
        super().__init__(root, padding=22, style="YV.Page.TFrame")
        self.root = root
        self.on_login = on_login

        self.username_var = tk.StringVar(master=self, value="")
        self.password_var = tk.StringVar(master=self, value="")
        self.error_var = tk.StringVar(master=self)

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self._build()

    def _build(self):
        hero = tk.Frame(self, bg=HERO, padx=23, pady=12)
        hero.grid(row=0, column=0, sticky="ew", pady=(0, 18))
        hero.columnconfigure(0, weight=1)

        heading = tk.Frame(hero, bg=HERO)
        heading.grid(row=0, column=0, sticky="w")
        make_label(heading, text="YOUTH VITAL SYSTEM", size=10, bold=True, color="#e7d9f7").pack(
            anchor="w"
        )
        make_label(heading, text="Login & Module Demo", size=26, bold=True, color=CARD).pack(
            anchor="w"
        )
        make_label(
            heading,
            color="#ffe6a4",
        ).pack(anchor="w", pady=(4, 0))
        draw_hero_art(hero, include_leaf=True)

        login_card = make_card(self, CARD)
        login_card.grid(row=1, column=0, ipadx=44, ipady=20)
        login_card.columnconfigure(1, weight=1)

        make_label(login_card, text="Account Login", size=17, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 4)
        )
        make_label(
            login_card,
            text="Sign in to access the dashboard and all four wellness modules.",
            size=10,
            color="#655c70",
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 14))

        make_label(login_card, text="Username", size=10, bold=True, color="#655c70").grid(
            row=2, column=0, sticky="w", pady=6
        )
        entry_user = ttk.Entry(
            login_card, textvariable=self.username_var, width=34, style="YV.Input.TEntry"
        )
        entry_user.grid(row=2, column=1, sticky="ew", padx=(14, 0), pady=6)

        make_label(login_card, text="Password", size=10, bold=True, color="#655c70").grid(
            row=3, column=0, sticky="w", pady=6
        )
        entry_pass = ttk.Entry(
            login_card, textvariable=self.password_var, width=34, show="*", style="YV.Input.TEntry"
        )
        entry_pass.grid(row=3, column=1, sticky="ew", padx=(14, 0), pady=6)

        entry_user.bind("<Return>", lambda _e: self._attempt_login())
        entry_pass.bind("<Return>", lambda _e: self._attempt_login())
        entry_user.focus_set()

        btn_row = tk.Frame(login_card, bg=CARD)
        btn_row.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(16, 4))
        ttk.Button(
            btn_row, text="Login", command=self._attempt_login, style="YV.Primary.TButton"
        ).pack(side="left", padx=(0, 10))
        ttk.Button(
            btn_row, text="Quick Demo", command=self._quick_demo, style="YV.Accent.TButton"
        ).pack(side="left")

        make_label(login_card, textvariable=self.error_var, color="#812c43").grid(
            row=5, column=0, columnspan=2, sticky="w", pady=(8, 0)
        )

    def _quick_demo(self):
        self.on_login(UserProfile("YouthVital", "Demo User", "All 4 Modules (Demo)"))

    def _attempt_login(self):
        uname = self.username_var.get().strip()
        pwd = self.password_var.get().strip()
        normalized = uname.lower().replace(" ", "")

        if uname == "" or (uname == "YouthVital" and pwd == "vital2026"):
            self._quick_demo()
            return

        if normalized in MEMBER_ROLES:
            uid, display_name, mod_label = MEMBER_ROLES[normalized]
            if pwd.lower() == uid.lower() or pwd == "vital2026":
                self.on_login(UserProfile(uid, display_name, mod_label))
                return

        self.error_var.set("Invalid credentials. Try YouthVital / vital2026 or a member username + ID.")

def main():
    root = tk.Tk()
    root.title("Youth Vital | Login & Dashboard")
    root.geometry("1020x720")
    root.minsize(820, 620)
    configure_youth_vital_styles(ttk.Style(root), "YV")

    active_holder = {"view": None}

    def show_login():
        for child in root.winfo_children():
            child.destroy()
        root.title("Youth Vital | Login & Dashboard")
        login_view = LoginScreen(root, open_dashboard)
        login_view.pack(fill="both", expand=True)
        active_holder["view"] = login_view

    def open_dashboard(user: UserProfile):
        for child in root.winfo_children():
            child.destroy()
        root.title(f"Youth Vital | Dashboard ({user.username})")
        active_holder["view"] = VitalDashboardApp(root, user, on_logout=show_login)

    show_login()
    root.mainloop()


if __name__ == "__main__":
    main()