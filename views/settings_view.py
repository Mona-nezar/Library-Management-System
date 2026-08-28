from tkinter import ttk

import translations


class SettingsView:

    def __init__(self, parent, on_language_saved=None):

        self.parent = parent
        self.on_language_saved = on_language_saved

        self.create_layout()

    # =====================================================
    # Layout
    # =====================================================

    def create_layout(self):

        self.main_frame = ttk.Frame(
            self.parent
        )

        self.main_frame.pack(
            fill="both",
            expand=True
        )

        # -------------------------------------------------
        # Header
        # -------------------------------------------------

        self.header_frame = ttk.Frame(
            self.main_frame
        )

        self.header_frame.pack(
            fill="x"
        )

        self.title_label = ttk.Label(
            self.header_frame,
            text=translations.t("settings"),
            style="Title.TLabel"
        )

        self.title_label.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.separator = ttk.Frame(
            self.main_frame,
            height=1,
            style="Separator.TFrame"
        )

        self.separator.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )

        # -------------------------------------------------
        # Content
        # -------------------------------------------------

        self.content_frame = ttk.Frame(
            self.main_frame
        )

        self.content_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # -------------------------------------------------
        # Language
        # -------------------------------------------------

        self.language_label = ttk.Label(
            self.content_frame,
            text=translations.t("language"),
            style="Field.TLabel"
        )

        self.language_label.pack(
            anchor="w",
            padx=20,
            pady=(10, 5)
        )

        self.language_combobox = ttk.Combobox(
            self.content_frame,
            values=[
                "English",
                "العربية"
            ],
            state="readonly",
            width=37
        )

        self.language_combobox.pack(
            anchor="w",
            padx=20,
            pady=(3, 15)
        )

        # -------------------------------------------------
        # Current Language
        # -------------------------------------------------

        if translations.current_language == "ar":

            self.language_combobox.set(
                "العربية"
            )

        else:

            self.language_combobox.set(
                "English"
            )

        # -------------------------------------------------
        # Save Button
        # -------------------------------------------------

        self.save_button = ttk.Button(
            self.content_frame,
            text=translations.t("save"),
            width=12,
            command=self.save_settings
        )

        self.save_button.pack(
            anchor="w",
            padx=20,
            pady=10
        )


    def save_settings(self):

        selected_language = self.language_combobox.get()

        if selected_language == "العربية":

            translations.set_language("ar")

        else:

            translations.set_language("en")

    # -------------------------------------------------
    # Update Combobox
    # -------------------------------------------------

        if translations.current_language == "ar":

            self.language_combobox.set(
                "العربية"
            )

        else:

            self.language_combobox.set(
                "English"
            )

    # -------------------------------------------------
    # Rebuild Interface
    # -------------------------------------------------

        if self.on_language_saved:

            self.on_language_saved()

