"""Tkinter view for Youth Vital Module 4 (Bond & Connect)."""

from datetime import datetime
import tkinter as tk
from tkinter import ttk

from social_module import SocialModule
from theme import (
    AMBER_WASH,
    BACKGROUND,
    BLUE_WASH,
    CARD,
    FONT,
    HERO,
    INK,
    LAVENDER,
    LIME,
    MUTED,
    PEACH,
    TEAL,
    configure_youth_vital_styles,
    draw_hero_art,
    make_card,
    make_label,
)


class SocialView(ttk.Frame):
    MOODS = ("Lonely", "Exhausted", "Normal", "Socially Energized")

    def __init__(self, parent, social: SocialModule):
        configure_youth_vital_styles(ttk.Style(parent), "YV")
        super().__init__(parent, padding=22, style="YV.Page.TFrame")
        self.social = social

        self.mood_var = tk.StringVar(master=self, value="Normal")
        self.note_var = tk.StringVar(master=self)
        self.friend_name_var = tk.StringVar(master=self)
        self.target_days_var = tk.StringVar(master=self, value="7")
        self.days_since_var = tk.StringVar(master=self, value="0")

        self.score_var = tk.StringVar(master=self)
        self.mood_display_var = tk.StringVar(master=self)
        self.recommendation_var = tk.StringVar(master=self)
        self.friend_count_var = tk.StringVar(master=self)
        self.alert_var = tk.StringVar(master=self)
        self.feedback_var = tk.StringVar(master=self)

        self.columnconfigure((0, 1), weight=1, uniform="social")
        self.rowconfigure(3, weight=1)
        self._build()
        self._refresh()

    def _build(self):
        hero = tk.Frame(self, bg=HERO, padx=23, pady=11)
        hero.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 14))
        hero.columnconfigure(0, weight=1)

        heading = tk.Frame(hero, bg=HERO)
        heading.grid(row=0, column=0, sticky="w")
        make_label(heading, text="Youth Vital", size=10, bold=True, color="#e7d9f7").pack(anchor="w")
        make_label(heading, text="Bond & Connect", size=28, bold=True, color=CARD).pack(anchor="w")
        make_label(
            heading, text=datetime.now().strftime("%A, %d %B"), size=10, color="#e7d9f7"
        ).pack(anchor="w", pady=(2, 0))
        draw_hero_art(hero)

        score_card = make_card(self, PEACH)
        score_card.grid(row=1, column=0, sticky="nsew", padx=(0, 7), pady=(0, 13))
        score_card.columnconfigure(0, weight=1)
        make_label(score_card, text="Social score", bold=True).grid(row=0, column=0, sticky="sw")
        make_label(score_card, textvariable=self.score_var, size=24, bold=True).grid(
            row=1, column=0, sticky="nw"
        )
        self.score_dial = tk.Canvas(
            score_card, width=70, height=70, bg=PEACH, borderwidth=0, highlightthickness=0
        )
        self.score_dial.grid(row=0, column=1, rowspan=2)
        self.score_dial.create_oval(9, 9, 61, 61, outline="#ecbaa0", width=7)
        self.score_arc = self.score_dial.create_arc(
            9, 9, 61, 61, start=90, extent=0, style="arc", outline="#983b45", width=7
        )
        self.score_dial.create_text(35, 35, text="%", fill="#873644", font=(FONT, 13, "bold"))

        mood_card = make_card(self, BLUE_WASH)
        mood_card.grid(row=1, column=1, sticky="nsew", padx=(7, 0), pady=(0, 13))
        mood_card.columnconfigure(0, weight=1)
        make_label(mood_card, text="Current mood", bold=True, color=TEAL).grid(
            row=0, column=0, sticky="sw"
        )
        make_label(
            mood_card, textvariable=self.mood_display_var, size=22, bold=True, color=TEAL
        ).grid(row=1, column=0, sticky="nw")

        self._build_checkin_card()
        self._build_pinger_and_ideas_card()
        self._build_friends_card()

        messages = tk.Frame(self, bg=BACKGROUND)
        messages.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        messages.columnconfigure(0, weight=1)
        self.alert_label = tk.Label(
            messages,
            textvariable=self.alert_var,
            bg=AMBER_WASH,
            fg="#6f4616",
            font=(FONT, 10),
            anchor="w",
            justify="left",
            padx=10,
            pady=4,
        )
        self.alert_label.grid(row=0, column=0, sticky="ew")
        make_label(messages, textvariable=self.feedback_var, color=MUTED).grid(
            row=1, column=0, sticky="ew", pady=(2, 0)
        )

    def _build_checkin_card(self):
        card = make_card(self)
        card.grid(row=2, column=0, sticky="nsew", padx=(0, 7), pady=(0, 13))
        card.columnconfigure(1, weight=1)

        make_label(card, text="Social battery check-in", size=14, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 6)
        )
        make_label(card, text="Mood", color=MUTED).grid(row=1, column=0, sticky="w", pady=2)
        ttk.Combobox(
            card,
            textvariable=self.mood_var,
            values=self.MOODS,
            state="readonly",
            width=22,
            style="YV.Input.TCombobox",
        ).grid(row=1, column=1, sticky="ew", padx=(12, 0), pady=2)

        make_label(card, text="Interaction note", color=MUTED).grid(
            row=2, column=0, sticky="w", pady=2
        )
        ttk.Entry(card, textvariable=self.note_var, style="YV.Input.TEntry").grid(
            row=2, column=1, sticky="ew", padx=(12, 0), pady=2
        )

        ttk.Button(
            card, text="Save check-in", command=self._log_mood, style="YV.Primary.TButton"
        ).grid(row=3, column=1, sticky="ew", padx=(12, 0), pady=(8, 0))

    def _build_pinger_and_ideas_card(self):
        extras = tk.Frame(self, bg=BACKGROUND)
        extras.grid(row=2, column=1, sticky="nsew", padx=(7, 0), pady=(0, 13))
        extras.columnconfigure(0, weight=1)
        extras.rowconfigure(1, weight=1)

        pinger = make_card(extras, "#eff9f7")
        pinger.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        pinger.columnconfigure(0, weight=1)
        make_label(pinger, text="Friendship pinger", size=14, bold=True).grid(
            row=0, column=0, sticky="w"
        )
        ttk.Button(
            pinger, text="Check overdue", command=self._check_overdue, style="YV.Accent.TButton"
        ).grid(row=0, column=1, sticky="e")

        ideas = make_card(extras, LIME)
        ideas.grid(row=1, column=0, sticky="nsew")
        ideas.columnconfigure(0, weight=1)
        make_label(ideas, text="Low-pressure outings", size=14, bold=True).grid(
            row=0, column=0, sticky="w"
        )
        ttk.Button(
            ideas, text="Suggest idea", command=self._suggest_outing, style="YV.Ideas.TButton"
        ).grid(row=0, column=1, sticky="e")
        make_label(
            ideas, textvariable=self.recommendation_var, color=MUTED, wraplength=290
        ).grid(row=1, column=0, columnspan=2, sticky="ew", pady=(6, 0))

    def _build_friends_card(self):
        card = make_card(self)
        card.grid(row=3, column=0, columnspan=2, sticky="nsew")
        card.columnconfigure(0, weight=1)
        card.rowconfigure(1, weight=1)

        header = tk.Frame(card, bg=CARD)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        make_label(header, text="Friend contacts", size=15, bold=True).pack(side="left")
        tk.Label(
            header,
            textvariable=self.friend_count_var,
            bg=LAVENDER,
            fg=HERO,
            padx=10,
            pady=3,
            font=(FONT, 9, "bold"),
        ).pack(side="right")

        self.friends_frame = tk.Frame(card, bg=CARD)
        self.friends_frame.grid(row=1, column=0, sticky="nsew")
        self.friends_frame.columnconfigure(0, weight=1)

        controls = tk.Frame(card, bg=CARD)
        controls.grid(row=2, column=0, sticky="ew", pady=(8, 0))

        make_label(controls, text="Name", color=MUTED).pack(side="left")
        ttk.Entry(controls, textvariable=self.friend_name_var, width=14, style="YV.Input.TEntry").pack(
            side="left", padx=(4, 8)
        )
        make_label(controls, text="Every (d)", color=MUTED).pack(side="left")
        ttk.Entry(controls, textvariable=self.target_days_var, width=5, style="YV.Input.TEntry").pack(
            side="left", padx=(4, 8)
        )
        make_label(controls, text="Last (d)", color=MUTED).pack(side="left")
        ttk.Entry(controls, textvariable=self.days_since_var, width=5, style="YV.Input.TEntry").pack(
            side="left", padx=(4, 8)
        )
        ttk.Button(
            controls, text="Add friend", command=self._add_friend, style="YV.Secondary.TButton"
        ).pack(side="left", padx=(0, 6))
        ttk.Button(
            controls, text="Remove", command=self._remove_friend, style="YV.Secondary.TButton"
        ).pack(side="left")

    def _get_friends(self) -> list[dict]:
        if hasattr(self.social, "friends_contacts"):
            return self.social.friends_contacts
        if hasattr(self.social, "_SocialModule__friends_contacts"):
            return getattr(self.social, "_SocialModule__friends_contacts", [])
        return getattr(self.social, "_SocialModule__friends_list", [])

    def _refresh_friends(self):
        for widget in self.friends_frame.winfo_children():
            widget.destroy()

        friends = self._get_friends()
        self.friend_count_var.set(f"{len(friends)} {'friend' if len(friends) == 1 else 'friends'}")
        if not friends:
            make_label(
                self.friends_frame, text="No friend contacts saved.", color=MUTED, pady=6
            ).pack(fill="x")
            return

        for friend in friends:
            overdue = friend["days_since"] > friend["target_days"]
            row = tk.Frame(
                self.friends_frame,
                bg="#fff5f5" if overdue else "#f7f2fa",
                padx=10,
                pady=6,
                highlightthickness=1,
                highlightbackground="#eee4f2",
            )
            row.pack(fill="x", pady=(0, 5))
            status = "Overdue" if overdue else "On track"
            make_label(
                row,
                text=f"{friend['name']}  —  Target: every {friend['target_days']}d  |  Last: {friend['days_since']}d ago  [{status}]",
                bold=overdue,
            ).pack(fill="x")

    def _refresh(self):
        score = self.social.daily_score
        self.score_var.set(f"{score:g} / 100")
        self.score_dial.itemconfigure(self.score_arc, extent=-min(score * 3.6, 359.9))
        mood = getattr(self.social, "_SocialModule__mood_status", "Normal")
        self.mood_display_var.set(mood)
        self._refresh_friends()

    def _log_mood(self):
        selected_mood = self.mood_var.get().strip() or "Normal"
        note = self.note_var.get().strip() or "Check-in"
        try:
            self.social.log_entry(selected_mood, note)
        except ValueError as err:
            self.feedback_var.set(str(err))
            return

        self.note_var.set("")
        self.feedback_var.set(f"Mood '{selected_mood}' checked in and saved.")
        self._refresh()

    def _check_overdue(self):
        overdue = self.social.ping_overdue_friends()
        if overdue:
            text = " | ".join(overdue)
            self.alert_var.set(text)
            self.feedback_var.set(f"{len(overdue)} overdue connection(s) found.")
        else:
            self.alert_var.set("")
            self.feedback_var.set("All friend check-ins are up to date!")
        self._refresh()

    def _suggest_outing(self):
        self.recommendation_var.set(self.social.get_recommendation())

    def _add_friend(self):
        name = self.friend_name_var.get().strip()
        try:
            target = int(self.target_days_var.get().strip())
            since = int(self.days_since_var.get().strip())
            if not name:
                raise ValueError("Enter a friend name.")
            self.social.add_friend_contact(name, target, since)
        except ValueError as err:
            self.feedback_var.set(f"Could not add friend: {err}")
            return
        self.friend_name_var.set("")
        self.feedback_var.set(f"Added {name}.")
        self._refresh()

    def _remove_friend(self):
        name = self.friend_name_var.get().strip()
        try:
            self.social.remove_friend_contact(name)
        except ValueError as err:
            self.feedback_var.set(str(err))
            return
        self.friend_name_var.set("")
        self.feedback_var.set(f"Removed {name}.")
        self._refresh()


def show_social_window(social: SocialModule, parent=None):
    window = tk.Toplevel(parent) if parent is not None else tk.Tk()
    window.title("Youth Vital | Bond & Connect")
    configure_youth_vital_styles(ttk.Style(window), "YV")
    window.geometry("1040x845")
    window.minsize(820, 740)
    SocialView(window, social).pack(fill="both", expand=True)
    if parent is None:
        window.mainloop()
    return window


def main():
    show_social_window(SocialModule())


if __name__ == "__main__":
    main()