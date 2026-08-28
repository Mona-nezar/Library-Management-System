from tkinter import ttk, messagebox
import tkinter as tk

from models.authors import (
    add_author,
    get_all_authors,
    update_author,
    delete_author,
    search_authors,
    get_author_by_id
)

from translations import t


class AuthorsView:

    def __init__(self, parent):

        self.NATIONALITIES = [
        "American",
        "Argentinian",
        "Australian",
        "Austrian",
        "Belgian",
        "Brazilian",
        "British",
        "Canadian",
        "Chinese",
        "Colombian",
        "Croatian",
        "Cuban",
        "Czech",
        "Danish",
        "Dutch",
        "Egyptian",
        "Finnish",
        "French",
        "German",
        "Greek",
        "Hungarian",
        "Indian",
        "Indonesian",
        "Iranian",
        "Iraqi",
        "Irish",
        "Israeli",
        "Italian",
        "Japanese",
        "Jordanian",
        "Kenyan",
        "Lebanese",
        "Libyan",
        "Mexican",
        "Moroccan",
        "Norwegian",
        "Pakistani",
        "Palestinian",
        "Polish",
        "Portuguese",
        "Romanian",
        "Russian",
        "Saudi",
        "Scottish",
        "Serbian",
        "South African",
        "South Korean",
        "Spanish",
        "Sudanese",
        "Swedish",
        "Swiss",
        "Syrian",
        "Tunisian",
        "Turkish",
        "Ukrainian",
        "Emirati",
        "Welsh"
    ]

        self.parent = parent
        self.selected_author_id = None

        self.create_layout()
        self.show_authors_table()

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

        self.header_frame = ttk.Frame(
            self.main_frame
        )

        self.header_frame.pack(
            fill="x"
        )

        self.title_label = ttk.Label(
            self.header_frame,
            text=t("authors"),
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

        self.toolbar_frame = ttk.Frame(
            self.main_frame
        )

        self.toolbar_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )

        self.add_button = ttk.Button(
            self.toolbar_frame,
            text=t("add_author"),
            command=self.show_add_author_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_author_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_author
        )

        self.delete_button.pack(
            side="left",
            padx=10
        )

        self.search_button = ttk.Button(
            self.toolbar_frame,
            text=t("search"),
            command=self.show_search_page
        )

        self.search_button.pack(
            side="left",
            padx=10
        )

        self.content_frame = ttk.Frame(
            self.main_frame
        )

        self.content_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

    # =====================================================
    # Content
    # =====================================================

    def clear_content(self):

        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # =====================================================
    # Authors Table
    # =====================================================

    def show_authors_table(self):

        self.clear_content()

        authors = get_all_authors()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.authors_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "name",
                "nationality"
            ),
            show="headings"
        )

        self.authors_table.heading(
            "id",
            text="ID"
        )

        self.authors_table.heading(
            "name",
            text=t("name")
        )

        self.authors_table.heading(
            "nationality",
            text=t("nationality")
        )

        self.authors_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.authors_table.column(
            "name",
            width=300,
            anchor="w"
        )

        self.authors_table.column(
            "nationality",
            width=300,
            anchor="w"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.authors_table.yview
        )

        self.authors_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.authors_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for author in authors:

            self.authors_table.insert(
                "",
                "end",
                values=author
            )

        self.authors_table.bind(
            "<<TreeviewSelect>>",
            self.select_author
        )

    # =====================================================
    # Add / Edit Form
    # =====================================================

    def show_add_author_form(self, edit_mode=False):

        self.clear_content()

        if not edit_mode:
            self.selected_author_id = None

        self.form_frame = ttk.Frame(
            self.content_frame
        )

        self.form_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.form_title = ttk.Label(
            self.form_frame,
            text=t("add_new_author"),
            style="FormTitle.TLabel"
        )

        self.form_title.pack(
            anchor="w",
            pady=(0, 20)
        )

        self.fields_frame = ttk.Frame(
            self.form_frame
        )

        self.fields_frame.pack(
            fill="x",
            pady=(10, 20)
        )

        # -------------------------------------------------
        # Name
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("name")
        )

        self.name_entry = self.create_entry(
            self.fields_frame
        )

        self.name_entry.focus()

        # -------------------------------------------------
        # Nationality
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("nationality")
        )

        self.nationality_combobox = ttk.Combobox(
            self.fields_frame,
            width=37,
            state="readonly"
        )

        self.nationality_combobox["values"] = (
            self.NATIONALITIES
        )

        self.nationality_combobox.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

        # -------------------------------------------------
        # About
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("about")
        )

        self.about_text = tk.Text(
            self.fields_frame,
            height=5,
            font=("arial", 12)
        )

        self.about_text.pack(
            fill="x",
            pady=(5, 15)
        )

        # -------------------------------------------------
        # Buttons
        # -------------------------------------------------

        self.buttons_frame = ttk.Frame(
            self.form_frame
        )

        self.buttons_frame.pack(
            fill="x",
            pady=20
        )

        self.save_button = ttk.Button(
            self.buttons_frame,
            text=t("save"),
            width=12,
            command=self.save_author
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_authors_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =====================================================
    # Edit Author
    # =====================================================

    def show_edit_author_form(self):

        if self.selected_author_id is None:

            messagebox.showwarning(
                t("edit_author"),
                t("please_select_author")
            )

            return

        self.show_add_author_form(
            edit_mode=True
        )

        self.form_title.config(
            text=t("edit_author")
        )

        author = get_author_by_id(
            self.selected_author_id
        )

        self.name_entry.insert(
            0,
            author[1]
        )

        self.nationality_combobox.set(
            author[2]
        )

        self.about_text.insert(
            "1.0",
            author[3]
        )

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):

        self.clear_content()

        search_name = ttk.Label(
            self.content_frame,
            text=t("search_author"),
            style="FormTitle.TLabel"
        )

        search_name.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.search_entry = ttk.Entry(
            self.content_frame,
            width=40
        )

        self.search_entry.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

        find_button = ttk.Button(
            self.content_frame,
            text=t("search"),
            command=self.search_authors
        )

        find_button.pack(
            anchor="w",
            padx=20
        )

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.search_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "ID",
                "Name",
                "Nationality"
            ),
            show="headings"
        )

        self.search_table.heading(
            "ID",
            text="ID"
        )

        self.search_table.heading(
            "Name",
            text=t("name")
        )

        self.search_table.heading(
            "Nationality",
            text=t("nationality")
        )

        self.search_table.column(
            "ID",
            width=10,
            anchor="center"
        )

        self.search_table.column(
            "Name",
            width=300,
            anchor="w"
        )

        self.search_table.column(
            "Nationality",
            width=200,
            anchor="w"
        )

        scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.search_table.yview
        )

        self.search_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.search_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.bottom_frame = ttk.Frame(
            self.content_frame
        )

        self.bottom_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

        cancel_button = ttk.Button(
            self.bottom_frame,
            text=t("cancel"),
            command=self.show_authors_table
        )

        cancel_button.pack(
            side="right"
        )

    # =====================================================
    # Save Author
    # =====================================================

    def save_author(self):

        name = self.name_entry.get().strip()

        nationality = self.nationality_combobox.get().strip()

        about = self.about_text.get(
            "1.0",
            "end"
        ).strip()

        if name == "":

            messagebox.showwarning(
                t("warning"),
                t("enter_author_name")
            )

            return

        if nationality == "":

            messagebox.showwarning(
                t("warning"),
                t("select_nationality")
            )

            return

        if self.selected_author_id is None:

            add_author(
                name,
                nationality,
                about
            )

            messagebox.showinfo(
                t("success"),
                t("author_added")
            )

        else:

            update_author(
                self.selected_author_id,
                name,
                nationality,
                about
            )

            messagebox.showinfo(
                t("success"),
                t("author_updated")
            )

        self.selected_author_id = None

        self.show_authors_table()

    # =====================================================
    # Select Author
    # =====================================================

    def select_author(self, event):

        selected = self.authors_table.selection()

        if selected:

            item = self.authors_table.item(
                selected[0]
            )

            values = item["values"]

            self.selected_author_id = values[0]

            self.selected_author = values

    # =====================================================
    # Delete Author
    # =====================================================

    def delete_selected_author(self):

        if self.selected_author_id is None:
            return

        answer = messagebox.askyesno(
            t("delete_author"),
            t("confirm_delete_author")
        )

        if answer:

            delete_author(
                self.selected_author_id
            )

            self.selected_author_id = None

            self.show_authors_table()

    # =====================================================
    # Search Author
    # =====================================================

    def search_authors(self):

        name = self.search_entry.get().strip()

        if name == "":

            messagebox.showwarning(
                t("search"),
                t("enter_author_name")
            )

            return

        authors = search_authors(name)

        for item in self.search_table.get_children():

            self.search_table.delete(item)

        for author in authors:

            self.search_table.insert(
                "",
                "end",
                values=author
            )

    # =====================================================
    # Helper Functions
    # =====================================================

    def create_label(self, parent, text):

        label = ttk.Label(
            parent,
            text=text,
            style="Field.TLabel"
        )

        label.pack(
            anchor="w",
            padx=20,
            pady=(10, 5)
        )

        return label

    def create_entry(self, parent):

        entry = ttk.Entry(
            parent,
            width=40
        )

        entry.pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        return entry