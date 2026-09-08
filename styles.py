from tkinter import ttk


COLORS = {
    "primary": "#3F6D85",
    "primary_dark": "#31576B",

    "sidebar": "#A7E2FF",

    "background": "#F2F7FA",
    "surface": "#FFFFFF",

    "text": "#1E2428",
    "text_light": "#FFFFFF",
    "muted": "#6B7280",

    "border": "#DDE4E8",

    "heading": "#355D70",

    "input_background": "#F8FCFF",
    "button_background": "#3F6D85",
    "button_hover": "#31576B",

    "scrollbar_trough": "#F2F7FA",
    "scrollbar_thumb": "#355D70",
    "scrollbar_hover": "#3F6D85",
}


def setup_styles(root):

    style = ttk.Style(root)
    style.theme_use("clam")

    # -------------------------
    # Frames
    # -------------------------

    style.configure(
        "TFrame",
        background=COLORS["background"]
    )

    style.configure(
        "Sidebar.TFrame",
        background=COLORS["sidebar"]
    )

    # -------------------------
    # Titles
    # -------------------------

    style.configure(
        "Title.TLabel",
        font=("Arial", 20, "bold"),
        foreground=COLORS["text"],
        background=COLORS["background"]
    )

    style.configure(
        "FormTitle.TLabel",
        font=("Arial", 16, "bold"),
        foreground=COLORS["text"],
        background=COLORS["background"]
    )

    style.configure(
        "Field.TLabel",
        font=("Arial", 12),
        foreground=COLORS["text"],
        background=COLORS["background"]
    )

    # -------------------------
    # Buttons
    # -------------------------

    style.configure(
        "TButton",
        font=("Arial", 11),
        padding=(14, 7),
        foreground=COLORS["text_light"],
        background=COLORS["button_background"],
        borderwidth=0
    )

    style.map(
        "TButton",
        foreground=[
            ("active", COLORS["text_light"]),
            ("pressed", COLORS["text_light"])
        ],
        background=[
            ("active", COLORS["button_hover"]),
            ("pressed", COLORS["button_hover"])
        ]
    )

    # -------------------------
    # Entry
    # -------------------------

    style.configure(
        "TEntry",
        padding=6,
        fieldbackground=COLORS["input_background"],
        foreground=COLORS["text"]
    )

    # -------------------------
    # Combobox
    # -------------------------

    style.configure(
        "TCombobox",
        padding=6,
        fieldbackground=COLORS["input_background"],
        background=COLORS["input_background"],
        foreground=COLORS["text"]
    )

    style.map(
        "TCombobox",
        fieldbackground=[
            ("readonly", COLORS["input_background"])
        ],
        foreground=[
            ("readonly", COLORS["text"])
        ],
        background=[
            ("active", COLORS["input_background"])
        ]
    )

    # -------------------------
    # Treeview
    # -------------------------

    style.configure(
        "Treeview",
        font=("Arial", 11),
        rowheight=32,
        background=COLORS["surface"],
        fieldbackground=COLORS["surface"],
        foreground=COLORS["text"]
    )

    style.configure(
        "Treeview.Heading",
        font=("Arial", 11, "bold"),
        padding=8,
        background=COLORS["heading"],
        foreground=COLORS["text_light"]
    )

    style.map(
        "Treeview",
        background=[
            ("selected", COLORS["primary"])
        ],
        foreground=[
            ("selected", COLORS["text_light"])
        ]
    )

    # -------------------------
    # Separator
    # -------------------------

    style.configure(
        "Separator.TFrame",
        background=COLORS["border"]
    )

   # -------------------------
   # Vertical Scrollbar
   # -------------------------

    style.configure(
        "Custom.Vertical.TScrollbar",
        background=COLORS["heading"],
        troughcolor=COLORS["background"],
        bordercolor=COLORS["heading"],
        arrowcolor=COLORS["text_light"],
        darkcolor=COLORS["heading"],
        lightcolor=COLORS["heading"])

    style.map(
        "Custom.Vertical.TScrollbar",
        background=[
            ("active", COLORS["scrollbar_hover"]),
            ("pressed", COLORS["scrollbar_hover"])],
        arrowcolor=[
            ("active", COLORS["scrollbar_hover"]),
            ("pressed", COLORS["scrollbar_hover"])])
