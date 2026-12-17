"""Shared Tkinter theme and UI helpers for Youth Vital."""

import tkinter as tk
from tkinter import ttk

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


def configure_youth_vital_styles(style: ttk.Style, prefix: str = "YV") -> None:
    """Apply the unified Youth Vital theme to ttk widgets."""
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    style.configure(f"{prefix}.Page.TFrame", background=BACKGROUND)
    style.configure(
        f"{prefix}.Input.TEntry",
        padding=(9, 7),
        fieldbackground=CARD,
        foreground=INK,
        bordercolor=LINE,
        lightcolor=CARD,
        darkcolor=CARD,
    )
    style.configure(
        f"{prefix}.Input.TCombobox",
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
        f"{prefix}.Input.TCombobox",
        fieldbackground=[("readonly", CARD)],
        foreground=[("readonly", INK)],
        selectbackground=[("readonly", CARD)],
        selectforeground=[("readonly", INK)],
    )

    button_specs = {
        f"{prefix}.Primary.TButton": (PLUM, CARD, "#503176"),
        f"{prefix}.Accent.TButton": ("#c7ebe5", TEAL, "#addfd7"),
        f"{prefix}.Ideas.TButton": ("#dce994", "#354407", "#cedf73"),
        f"{prefix}.Secondary.TButton": (LAVENDER, HERO, "#dfd2f7"),
    }
    for style_name, (bg, fg, hover) in button_specs.items():
        style.configure(
            style_name,
            background=bg,
            foreground=fg,
            bordercolor=bg,
            lightcolor=bg,
            darkcolor=bg,
            padding=(12, 8),
            font=(FONT, 10, "bold"),
        )
        style.map(
            style_name,
            background=[("pressed", hover), ("active", hover)],
            bordercolor=[("focus", "#8d6db2")],
        )


def make_label(parent, *, size: int = 10, bold: bool = False, color: str = INK, **options) -> tk.Label:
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


def make_card(parent, color: str = CARD) -> tk.Frame:
    return tk.Frame(
        parent,
        bg=color,
        padx=17,
        pady=12,
        highlightthickness=1,
        highlightbackground=LINE,
    )


def draw_hero_art(parent: tk.Widget, *, include_leaf: bool = False) -> tk.Canvas:
    art = tk.Canvas(
        parent, width=300, height=88, bg=HERO, borderwidth=0, highlightthickness=0
    )
    art.grid(row=0, column=1, sticky="e")
    art.create_oval(154, -18, 298, 126, outline="#725898", width=1)
    art.create_oval(166, -7, 287, 114, outline="#725898", width=1)
    art.create_oval(179, 4, 273, 98, fill="#f9a37e", outline="")
    art.create_arc(187, 12, 265, 90, start=18, extent=147, fill="#ffe6a4", outline="")
    art.create_arc(187, 12, 265, 90, start=196, extent=148, fill="#ffa9b9", outline="")
    if include_leaf:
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
    return art