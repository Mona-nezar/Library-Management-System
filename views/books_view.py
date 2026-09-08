import sqlite3
from tkinter import ttk, messagebox
import tkinter as tk

from models.book import (
    add_book,
    get_all_books,
    delete_book,
    search_books,
    update_book,
    get_book_by_id
)

from models.authors import get_author_names
from models.publishers import get_publisher_names
from translations import t


class BooksView:

    def __init__(self, parent):
        """Initialize the books view and display the books table."""

        self.parent = parent
        self.selected_book_id = None

        self.create_layout()
        self.show_books_table()

    def create_layout(self):
        """Create the main layout of the books view."""

        self.main_frame = ttk.Frame(self.parent)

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
            text=t("books"),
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
            text=t("add_book"),
            command=self.show_add_book_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_book_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_book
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
        """Remove all widgets from the content area."""

        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_books_table(self):
        """Display all books in the books table."""

        # نعيد تصفير التحديد هنا دائمًا (انظر شرح نفس الإصلاح في authors_view.py)
        self.selected_book_id = None

        self.clear_content()

        books = get_all_books()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.books_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "title",
                "author",
                "publisher",
                "price",
                "quantity"
            ),
            show="headings"
        )

        self.books_table.heading(
            "id",
            text="ID"
        )

        self.books_table.heading(
            "title",
            text=t("title")
        )

        self.books_table.heading(
            "author",
            text=t("author")
        )

        self.books_table.heading(
            "publisher",
            text=t("publisher")
        )

        self.books_table.heading(
            "price",
            text=t("price")
        )

        self.books_table.heading(
            "quantity",
            text=t("quantity")
        )

        self.books_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.books_table.column(
            "title",
            width=300
        )

        self.books_table.column(
            "author",
            width=200
        )

        self.books_table.column(
            "publisher",
            width=200
        )

        self.books_table.column(
            "price",
            width=120,
            anchor="center"
        )

        self.books_table.column(
            "quantity",
            width=100,
            anchor="center"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.books_table.yview
        )

        self.books_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.books_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for book in books:
            self.books_table.insert(
                "",
                "end",
                values=book
            )

        self.books_table.bind(
            "<<TreeviewSelect>>",
            self.select_book
        )

    # =====================================================
    # Add / Edit Form
    # =====================================================

    def show_add_book_form(self, edit_mode=False):
        """Display the form for adding or editing a book."""

        self.clear_content()

        if not edit_mode:
            self.selected_book_id = None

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
            text=t("add_new_book"),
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

        self.create_label(
            self.fields_frame,
            t("title")
        )

        self.title_entry = self.create_entry(
            self.fields_frame
        )

        self.title_entry.focus()

        # -------------------------------------------------
        # Author
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("author")
        )

        self.author_combobox = ttk.Combobox(
            self.fields_frame,
            width=37,
            state="readonly"
        )

        self.author_combobox["values"] = get_author_names()

        self.author_combobox.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

        # -------------------------------------------------
        # Publisher
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("publisher")
        )

        self.publisher_combobox = ttk.Combobox(
            self.fields_frame,
            width=37,
            state="readonly"
        )

        self.publisher_combobox["values"] = get_publisher_names()

        self.publisher_combobox.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

        # -------------------------------------------------
        # Sale Price
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("default_sale_price")
        )

        self.default_sale_price_entry = self.create_entry(
            self.fields_frame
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
            height=5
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
            pady=(10, 5)
        )

        self.save_button = ttk.Button(
            self.buttons_frame,
            text=t("save"),
            width=12,
            command=self.save_book
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_books_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =====================================================
    # Edit Book
    # =====================================================

    def show_edit_book_form(self):
        """Display the selected book data in the edit form."""

        if self.selected_book_id is None:

            messagebox.showwarning(
                t("edit_book"),
                t("please_select_book")
            )

            return

        book = get_book_by_id(
            self.selected_book_id
        )

        if book is None:

            messagebox.showwarning(
                t("edit_book"),
                t("please_select_book")
            )

            self.selected_book_id = None

            return

        self.show_add_book_form(
            edit_mode=True
        )

        self.form_title.config(
            text=t("edit_book")
        )

        self.title_entry.insert(
            0,
            book[0]
        )

        self.author_combobox.set(
            book[1]
        )

        self.publisher_combobox.set(
            book[2]
        )

        self.default_sale_price_entry.insert(
            0,
            book[3]
        )

        self.about_text.insert(
            "1.0",
            book[4] or ""
        )

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):
        """Display the book search page."""

        self.clear_content()

        search_title = ttk.Label(
            self.content_frame,
            text=t("search_book"),
            style="FormTitle.TLabel"
        )

        search_title.pack(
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
            command=self.search_book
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
                "Title",
                "Author",
                "Publisher",
                "Price"
            ),
            show="headings"
        )

        self.search_table.heading(
            "ID",
            text="ID"
        )

        self.search_table.heading(
            "Title",
            text=t("title")
        )

        self.search_table.heading(
            "Author",
            text=t("author")
        )

        self.search_table.heading(
            "Publisher",
            text=t("publisher")
        )

        self.search_table.heading(
            "Price",
            text=t("price")
        )

        self.search_table.column(
            "ID",
            width=10,
            anchor="center"
        )

        self.search_table.column(
            "Title",
            width=300,
            anchor="w"
        )

        self.search_table.column(
            "Author",
            width=200,
            anchor="w"
        )

        self.search_table.column(
            "Publisher",
            width=200,
            anchor="w"
        )

        self.search_table.column(
            "Price",
            width=120,
            anchor="center"
        )

        self.search_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.search_table.yview
        )

        self.search_table.configure(
            yscrollcommand=self.search_scrollbar.set
        )

        self.search_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.search_scrollbar.pack(
            side="right",
            fill="y"
        )

        self.search_table.bind(
            "<<TreeviewSelect>>",
            self.select_book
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
            command=self.show_books_table
        )

        cancel_button.pack(
            side="right"
        )

    # =====================================================
    # Operations
    # =====================================================

    def save_book(self):
        """Validate and save the current book data."""

        title = self.title_entry.get().strip()

        author = self.author_combobox.get().strip()

        publisher = self.publisher_combobox.get().strip()

        sale_price = self.default_sale_price_entry.get().strip()

        about = self.about_text.get(
            "1.0",
            "end"
        ).strip()

        if title == "":

            messagebox.showwarning(
                t("warning"),
                t("enter_book_title")
            )

            return

        if author == "":

            messagebox.showwarning(
                t("warning"),
                t("select_author")
            )

            return

        if publisher == "":

            messagebox.showwarning(
                t("warning"),
                t("select_publisher")
            )

            return

        if sale_price == "":

            messagebox.showwarning(
                t("warning"),
                t("enter_sale_price")
            )

            return

        try:
            sale_price = float(sale_price)
        except ValueError:

            messagebox.showwarning(
                t("warning"),
                t("enter_sale_price")
            )

            return

        if sale_price < 0:

            messagebox.showwarning(
                t("warning"),
                t("enter_sale_price")
            )

            return

        try:

            if self.selected_book_id is None:

                add_book(
                    title,
                    author,
                    publisher,
                    sale_price,
                    about
                )

                messagebox.showinfo(
                    t("success"),
                    t("book_added")
                )

            else:

                update_book(
                    self.selected_book_id,
                    title,
                    author,
                    publisher,
                    sale_price,
                    about
                )

                messagebox.showinfo(
                    t("success"),
                    t("book_updated")
                )

        except ValueError as error:

            messagebox.showerror(
                t("warning"),
                str(error)
            )

            return

        self.selected_book_id = None

        self.show_books_table()

    # =====================================================
    # Select Book
    # =====================================================

    def select_book(self, event):
        """Store the ID of the selected book."""

        # نستخدم event.widget بدل الإشارة الثابتة لجدول واحد، لأن هذه
        # الدالة أصبحت مربوطة بكل من الجدول الرئيسي وجدول نتائج البحث.
        selected = event.widget.selection()

        if selected:

            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_book_id = values[0]

    # =====================================================
    # Delete Book
    # =====================================================

    def delete_selected_book(self):
        """Delete the selected book after confirmation."""

        if self.selected_book_id is None:
            return

        answer = messagebox.askyesno(
            t("delete_book"),
            t("confirm_delete_book")
        )

        if answer:

            try:
                delete_book(
                    self.selected_book_id
                )

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    t("delete_book"),
                    t("book_has_records_cannot_delete")
                )

                return

            self.selected_book_id = None

            self.show_books_table()

    # =====================================================
    # Search Book
    # =====================================================

    def search_book(self):
        """Search for books by title and display the results."""

        title = self.search_entry.get().strip()

        if title == "":

            messagebox.showwarning(
                t("search"),
                t("enter_book_title")
            )

            return

        books = search_books(title)

        for item in self.search_table.get_children():

            self.search_table.delete(item)

        for book in books:

            self.search_table.insert(
                "",
                "end",
                values=book
            )

    # =====================================================
    # Helper Functions
    # =====================================================

    def create_label(self, parent, text):
        """Create and return a styled form label."""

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
        """Create and return a form entry field."""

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
