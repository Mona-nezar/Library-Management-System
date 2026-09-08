import tkinter as tk
from tkinter import ttk, messagebox

from translations import t

from models.damaged import (
    add_damage,
    get_all_damaged,
    get_damage_by_id,
    update_damage,
    delete_damage,
    search_damaged as search_damaged_model
)

from models.book import (
    get_book_names,
    get_book_by_id,
    get_book_id
)

from models.employees import (
    get_employee_names,
    get_employee_by_id,
    get_employee_id
)

from models.date_helper import (
    get_days,
    get_months,
    get_years,
    build_date,
    get_today_values
)


class DamagedView:

    def __init__(self, parent):
        """Initialize the damaged books view and display the damage table."""

        self.parent = parent
        self.selected_damage_id = None

        self.create_layout()
        self.show_damaged_table()

    # =====================================================
    # Layout
    # =====================================================

    def create_layout(self):
        """Create the main layout of the damaged books view."""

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
            text=t("damaged_books"),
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
        # Toolbar
        # -------------------------------------------------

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
            text=t("add_damage"),
            command=self.show_add_damage_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_damage_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_damage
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
            pady=(0, 20)
        )

    # =====================================================
    # Clear Content
    # =====================================================

    def clear_content(self):
        """Remove all widgets from the content area."""

        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # =====================================================
    # Damaged Table
    # =====================================================

    def show_damaged_table(self):
        """Display all damaged book records in the table."""

        self.clear_content()
        self.selected_damage_id = None

        damaged = get_all_damaged()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.damaged_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "book",
                "employee",
                "damage_date",
                "cause_damage",
                "quantity"
            ),
            show="headings"
        )

        self.damaged_table.heading(
            "id",
            text="ID"
        )

        self.damaged_table.heading(
            "book",
            text=t("book")
        )

        self.damaged_table.heading(
            "employee",
            text=t("employee")
        )

        self.damaged_table.heading(
            "damage_date",
            text=t("damage_date")
        )

        self.damaged_table.heading(
            "cause_damage",
            text=t("cause_of_damage")
        )

        self.damaged_table.heading(
            "quantity",
            text=t("quantity")
        )

        self.damaged_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.damaged_table.column(
            "book",
            width=250,
            anchor="w"
        )

        self.damaged_table.column(
            "employee",
            width=180,
            anchor="w"
        )

        self.damaged_table.column(
            "damage_date",
            width=150,
            anchor="center"
        )

        self.damaged_table.column(
            "cause_damage",
            width=250,
            anchor="w"
        )

        self.damaged_table.column(
            "quantity",
            width=100,
            anchor="center"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.damaged_table.yview
        )

        self.damaged_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.damaged_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for damage in damaged:

            self.damaged_table.insert(
                "",
                "end",
                values=damage
            )

        self.damaged_table.bind(
            "<<TreeviewSelect>>",
            self.select_damage
        )

    # =====================================================
    # Add Damage Form
    # =====================================================

    def show_add_damage_form(self, edit_mode=False):
        """Display the form for adding or editing a damage record."""

        self.clear_content()

        if not edit_mode:
            self.selected_damage_id = None

        self.form_frame = ttk.Frame(
            self.content_frame
        )

        self.form_frame.pack(
            fill="both",
            expand=True
        )

        self.form_title = ttk.Label(
            self.form_frame,
            text=(
                t("edit_damage")
                if edit_mode
                else t("add_new_damage")
            ),
            style="FormTitle.TLabel"
        )

        self.form_title.pack(
            anchor="w",
            padx=20,
            pady=(10, 10)
        )

        # =================================================
        # Scrollable Form Area
        # =================================================

        self.form_area = ttk.Frame(
            self.form_frame
        )

        self.form_area.pack(
            fill="both",
            expand=True,
            padx=20
        )

        self.form_canvas = tk.Canvas(
            self.form_area,
            highlightthickness=0
        )

        self.form_scrollbar = ttk.Scrollbar(
            self.form_area,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.form_canvas.yview
        )

        self.form_canvas.configure(
            yscrollcommand=self.form_scrollbar.set
        )

        self.form_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.form_scrollbar.pack(
            side="right",
            fill="y"
        )

        self.fields_frame = ttk.Frame(
            self.form_canvas
        )

        self.form_window = self.form_canvas.create_window(
            (0, 0),
            window=self.fields_frame,
            anchor="nw"
        )

        self.fields_frame.bind(
            "<Configure>",
            lambda event: self.form_canvas.configure(
                scrollregion=self.form_canvas.bbox("all")
            )
        )

        self.form_canvas.bind(
            "<Configure>",
            lambda event: self.form_canvas.itemconfig(
                self.form_window,
                width=event.width
            )
        )

        # =================================================
        # Book
        # =================================================

        self.create_label(
            self.fields_frame,
            t("book")
        )

        self.book_combobox = ttk.Combobox(
            self.fields_frame,
            width=37,
            state="readonly"
        )

        self.book_combobox["values"] = get_book_names()

        self.book_combobox.pack(
            anchor="w",
            padx=20,
            pady=(3, 8)
        )

        # =================================================
        # Employee
        # =================================================

        self.create_label(
            self.fields_frame,
            t("employee")
        )

        self.employee_combobox = ttk.Combobox(
            self.fields_frame,
            width=37,
            state="readonly"
        )

        self.employee_combobox["values"] = get_employee_names()

        self.employee_combobox.pack(
            anchor="w",
            padx=20,
            pady=(3, 8)
        )

        # =================================================
        # Damage Date
        # =================================================

        self.create_label(
            self.fields_frame,
            t("damage_date")
        )

        self.create_date_selector(
            self.fields_frame
        )

        # =================================================
        # Cause of Damage
        # =================================================

        self.create_label(
            self.fields_frame,
            t("cause_of_damage")
        )

        self.cause_damage_entry = self.create_entry(
            self.fields_frame
        )

        # =================================================
        # Quantity
        # =================================================

        self.create_label(
            self.fields_frame,
            t("quantity")
        )

        self.quantity_entry = self.create_entry(
            self.fields_frame
        )

        # =================================================
        # Buttons
        # =================================================

        self.buttons_frame = ttk.Frame(
            self.form_frame
        )

        self.buttons_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.save_button = ttk.Button(
            self.buttons_frame,
            text=t("save"),
            width=12,
            command=self.save_damage
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_damaged_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

        # Set today's date for a new damage record

        if not edit_mode:

            day, month, year = get_today_values()

            self.damage_day_combobox.set(day)
            self.damage_month_combobox.set(month)
            self.damage_year_combobox.set(year)

    # =====================================================
    # Date Selector
    # =====================================================

    def create_date_selector(self, parent):
        """Create the day, month, and year selectors for the damage date."""

        self.damage_date_frame = ttk.Frame(
            parent
        )

        self.damage_date_frame.pack(
            anchor="w",
            padx=20,
            pady=(3, 8)
        )

        self.damage_day_combobox = ttk.Combobox(
            self.damage_date_frame,
            width=7,
            state="readonly"
        )

        self.damage_day_combobox["values"] = get_days()

        self.damage_day_combobox.pack(
            side="left",
            padx=(0, 5)
        )

        self.damage_month_combobox = ttk.Combobox(
            self.damage_date_frame,
            width=14,
            state="readonly"
        )

        self.damage_month_combobox["values"] = get_months()

        self.damage_month_combobox.pack(
            side="left",
            padx=5
        )

        self.damage_year_combobox = ttk.Combobox(
            self.damage_date_frame,
            width=8,
            state="readonly"
        )

        self.damage_year_combobox["values"] = get_years()

        self.damage_year_combobox.pack(
            side="left",
            padx=(5, 0)
        )

    # =====================================================
    # Save Damage
    # =====================================================

    def save_damage(self):
        """Validate and save the current damaged book record."""

        book_name = self.book_combobox.get().strip()
        employee_name = self.employee_combobox.get().strip()
        cause_damage = self.cause_damage_entry.get().strip()
        quantity = self.quantity_entry.get().strip()

        # -------------------------------------------------
        # Build Date
        # -------------------------------------------------

        damage_date = build_date(
            self.damage_day_combobox.get(),
            self.damage_month_combobox.get(),
            self.damage_year_combobox.get()
        )

        # -------------------------------------------------
        # Validation
        # -------------------------------------------------

        if book_name == "":

            messagebox.showwarning(
                t("warning"),
                t("please_select_book")
            )

            return

        if employee_name == "":

            messagebox.showwarning(
                t("warning"),
                t("please_select_employee")
            )

            return

        if damage_date is None:

            messagebox.showwarning(
                t("warning"),
                t("please_select_valid_damage_date")
            )

            return

        if cause_damage == "":

            messagebox.showwarning(
                t("warning"),
                t("please_enter_cause_of_damage")
            )

            return

        if quantity == "":

            messagebox.showwarning(
                t("warning"),
                t("please_enter_quantity")
            )

            return

        try:

            quantity = int(quantity)

        except ValueError:

            messagebox.showwarning(
                t("warning"),
                t("quantity_must_be_integer")
            )

            return

        if quantity <= 0:

            messagebox.showwarning(
                t("warning"),
                t("quantity_must_be_greater_than_zero")
            )

            return

        # -------------------------------------------------
        # نتحقق من وجود الكتاب والموظف فعليًا هنا (بدل الاعتماد فقط
        # على القيمة المُرجعة False من add_damage/update_damage، التي
        # قد تعني أيضًا "كمية غير كافية" - هذا يضمن أن رسالة
        # "الكمية غير كافية" لاحقًا تكون دقيقة فعلاً)
        # -------------------------------------------------

        if get_book_id(book_name) is None:

            messagebox.showwarning(
                t("warning"),
                t("please_select_book")
            )

            return

        if get_employee_id(employee_name) is None:

            messagebox.showwarning(
                t("warning"),
                t("please_select_employee")
            )

            return

        # -------------------------------------------------
        # Add
        # -------------------------------------------------

        if self.selected_damage_id is None:

            result = add_damage(
                book_name,
                employee_name,
                damage_date,
                cause_damage,
                quantity
            )

            if result is False:

                messagebox.showwarning(
                    t("warning"),
                    t("not_enough_books")
                )

                return

            messagebox.showinfo(
                t("success"),
                t("damage_added_successfully")
            )

        # -------------------------------------------------
        # Update
        # -------------------------------------------------

        else:

            result = update_damage(
                self.selected_damage_id,
                book_name,
                employee_name,
                damage_date,
                cause_damage,
                quantity
            )

            if result is False:

                messagebox.showwarning(
                    t("warning"),
                    t("not_enough_books")
                )

                return

            messagebox.showinfo(
                t("success"),
                t("damage_updated_successfully")
            )

        self.selected_damage_id = None

        self.show_damaged_table()

    # =====================================================
    # Select Damage
    # =====================================================

    def select_damage(self, event):
        """Store the ID of the selected damaged book record."""

        selected = event.widget.selection()

        if selected:

            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_damage_id = values[0]

    # =====================================================
    # Edit Damage
    # =====================================================

    def show_edit_damage_form(self):
        """Display the selected damage record in the edit form."""

        if self.selected_damage_id is None:

            messagebox.showwarning(
                t("edit_damage"),
                t("please_select_damage_record")
            )

            return

        damage = get_damage_by_id(
            self.selected_damage_id
        )

        if damage is None:

            self.selected_damage_id = None

            messagebox.showwarning(
                t("edit_damage"),
                t("please_select_damage_record")
            )

            return

        self.show_add_damage_form(
            edit_mode=True
        )

        book = get_book_by_id(
            damage[1]
        )

        employee = get_employee_by_id(
            damage[2]
        )

        if book is not None:

            self.book_combobox.set(
                book[0]
            )

        if employee is not None:

            self.employee_combobox.set(
                employee[1]
            )

        # -------------------------------------------------
        # Set Date
        # -------------------------------------------------

        damage_date = damage[3]

        if damage_date:

            try:

                year, month, day = damage_date.split("-")

                self.damage_day_combobox.set(
                    str(int(day))
                )

                month_names = get_months()

                month_number = int(month)

                self.damage_month_combobox.set(
                    month_names[month_number - 1]
                )

                self.damage_year_combobox.set(
                    year
                )

            except (ValueError, IndexError):

                pass

        self.cause_damage_entry.insert(
            0,
            damage[4] or ""
        )

        self.quantity_entry.insert(
            0,
            damage[5]
        )

    # =====================================================
    # Delete Damage
    # =====================================================

    def delete_selected_damage(self):
        """Delete the selected damage record after confirmation."""

        if self.selected_damage_id is None:

            messagebox.showwarning(
                t("delete"),
                t("please_select_damage_record")
            )

            return

        answer = messagebox.askyesno(
            t("delete"),
            t("are_you_sure_delete_damage")
        )

        if answer:

            result = delete_damage(
                self.selected_damage_id
            )

            if result:

                messagebox.showinfo(
                    t("success"),
                    t("damage_deleted_successfully")
                )

                self.selected_damage_id = None

                self.show_damaged_table()

            else:

                messagebox.showwarning(
                    t("delete"),
                    t("please_select_damage_record")
                )

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):
        """Display the damaged books search page."""

        self.clear_content()

        search_title = ttk.Label(
            self.content_frame,
            text=t("search_damaged_books"),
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
            command=self.search_damaged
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
                "id",
                "book",
                "employee",
                "damage_date",
                "cause_damage",
                "quantity"
            ),
            show="headings"
        )

        self.search_table.heading(
            "id",
            text="ID"
        )

        self.search_table.heading(
            "book",
            text=t("book")
        )

        self.search_table.heading(
            "employee",
            text=t("employee")
        )

        self.search_table.heading(
            "damage_date",
            text=t("damage_date")
        )

        self.search_table.heading(
            "cause_damage",
            text=t("cause_of_damage")
        )

        self.search_table.heading(
            "quantity",
            text=t("quantity")
        )

        self.search_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.search_table.column(
            "book",
            width=250,
            anchor="w"
        )

        self.search_table.column(
            "employee",
            width=180,
            anchor="w"
        )

        self.search_table.column(
            "damage_date",
            width=150,
            anchor="center"
        )

        self.search_table.column(
            "cause_damage",
            width=250,
            anchor="w"
        )

        self.search_table.column(
            "quantity",
            width=100,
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
            self.select_damage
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
            command=self.show_damaged_table
        )

        cancel_button.pack(
            side="right"
        )

    # =====================================================
    # Search Damage
    # =====================================================

    def search_damaged(self):
        """Search for damaged books by title and display the results."""

        book_title = self.search_entry.get().strip()

        if book_title == "":

            messagebox.showwarning(
                t("search"),
                t("please_enter_book_title")
            )

            return

        damaged = search_damaged_model(
            book_title
        )

        for item in self.search_table.get_children():

            self.search_table.delete(
                item
            )

        for damage in damaged:

            self.search_table.insert(
                "",
                "end",
                values=damage
            )

    # =====================================================
    # Helper: Label
    # =====================================================

    def create_label(
        self,
        parent,
        text
    ):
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

    # =====================================================
    # Helper: Entry
    # =====================================================

    def create_entry(
        self,
        parent
    ):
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
