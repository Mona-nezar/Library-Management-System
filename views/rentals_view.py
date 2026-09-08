import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta

from models.rentals import (
    add_rental,
    get_all_rentals,
    get_active_rentals,
    get_rental_by_id,
    update_rental,
    delete_rental,
    search_rentals,
    return_rental
)

from models.book import (
    get_book_names,
    get_book_by_id
)

from models.employees import (
    get_employee_names,
    get_employee_by_id
)

from models.customers import (
    get_customer_names,
    get_customer_by_id
)

from models.date_helper import (
    get_days,
    get_months,
    get_years,
    build_date,
    get_today_values
)

from translations import t


class RentalsView:

    def __init__(self, parent):
        """Initialize the rentals view and display the rentals table."""

        self.parent = parent
        self.selected_rental_id = None

        self.create_layout()
        self.show_rentals_table()

    # =========================================================
    # MAIN LAYOUT
    # =========================================================

    def create_layout(self):
        """Create the main layout of the rentals view."""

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
            text=t("rentals"),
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
            text=t("add_rental"),
            command=self.show_add_rental_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.active_button = ttk.Button(
            self.toolbar_frame,
            text=t("active_rentals"),
            command=self.show_active_rentals
        )

        self.active_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_rental_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_rental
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

    # =========================================================
    # CLEAR CONTENT
    # =========================================================

    def clear_content(self):
        """Remove all widgets from the content area."""

        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # =========================================================
    # ALL RENTALS TABLE
    # =========================================================

    def show_rentals_table(self):
        """Display all completed rentals in the rentals table."""

        self.clear_content()

        self.selected_rental_id = None

        rentals = get_all_rentals()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.rentals_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "book",
                "employee",
                "customer",
                "borrow_date",
                "due_date",
                "return_date",
                "borrow_price",
                "quantity"
            ),
            show="headings"
        )

        self.rentals_table.heading(
            "id",
            text=t("ID")
        )

        self.rentals_table.heading(
            "book",
            text=t("book")
        )

        self.rentals_table.heading(
            "employee",
            text=t("employee")
        )

        self.rentals_table.heading(
            "customer",
            text=t("customer")
        )

        self.rentals_table.heading(
            "borrow_date",
            text=t("borrow_date")
        )

        self.rentals_table.heading(
            "due_date",
            text=t("due_date")
        )

        self.rentals_table.heading(
            "return_date",
            text=t("return_date")
        )

        self.rentals_table.heading(
            "borrow_price",
            text=t("borrow_price")
        )

        self.rentals_table.heading(
            "quantity",
            text=t("quantity")
        )

        self.rentals_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.rentals_table.column(
            "book",
            width=220,
            anchor="w"
        )

        self.rentals_table.column(
            "employee",
            width=160,
            anchor="w"
        )

        self.rentals_table.column(
            "customer",
            width=160,
            anchor="w"
        )

        self.rentals_table.column(
            "borrow_date",
            width=120,
            anchor="center"
        )

        self.rentals_table.column(
            "due_date",
            width=120,
            anchor="center"
        )

        self.rentals_table.column(
            "return_date",
            width=120,
            anchor="center"
        )

        self.rentals_table.column(
            "borrow_price",
            width=120,
            anchor="center"
        )

        self.rentals_table.column(
            "quantity",
            width=90,
            anchor="center"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.rentals_table.yview
        )

        self.rentals_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.rentals_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for rental in rentals:
            self.rentals_table.insert(
                "",
                "end",
                values=rental
            )

        self.rentals_table.bind(
            "<<TreeviewSelect>>",
            self.select_rental
        )

    # =========================================================
    # ACTIVE RENTALS TABLE
    # =========================================================

    def show_active_rentals(self):
        """Display all currently active rentals."""

        self.clear_content()

        self.selected_rental_id = None

        rentals = get_active_rentals()

        self.active_title = ttk.Label(
            self.content_frame,
            text=t("active_rentals"),
            style="FormTitle.TLabel"
        )

        self.active_title.pack(
            anchor="w",
            padx=20,
            pady=(10, 10)
        )

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True,
            padx=20
        )

        self.active_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "book",
                "employee",
                "customer",
                "borrow_date",
                "due_date",
                "borrow_price",
                "quantity"
            ),
            show="headings"
        )

        self.active_table.heading(
            "id",
            text=t("ID")
        )

        self.active_table.heading(
            "book",
            text=t("book")
        )

        self.active_table.heading(
            "employee",
            text=t("employee")
        )

        self.active_table.heading(
            "customer",
            text=t("customer")
        )

        self.active_table.heading(
            "borrow_date",
            text=t("borrow_date")
        )

        self.active_table.heading(
            "due_date",
            text=t("due_date")
        )

        self.active_table.heading(
            "borrow_price",
            text=t("borrow_price")
        )

        self.active_table.heading(
            "quantity",
            text=t("quantity")
        )

        self.active_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.active_table.column(
            "book",
            width=230,
            anchor="w"
        )

        self.active_table.column(
            "employee",
            width=160,
            anchor="w"
        )

        self.active_table.column(
            "customer",
            width=160,
            anchor="w"
        )

        self.active_table.column(
            "borrow_date",
            width=120,
            anchor="center"
        )

        self.active_table.column(
            "due_date",
            width=120,
            anchor="center"
        )

        self.active_table.column(
            "borrow_price",
            width=120,
            anchor="center"
        )

        self.active_table.column(
            "quantity",
            width=90,
            anchor="center"
        )

        self.active_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.active_table.yview
        )

        self.active_table.configure(
            yscrollcommand=self.active_scrollbar.set
        )

        self.active_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.active_scrollbar.pack(
            side="right",
            fill="y"
        )

        for rental in rentals:
            self.active_table.insert(
                "",
                "end",
                values=rental
            )

        self.active_table.bind(
            "<<TreeviewSelect>>",
            self.select_rental
        )

        self.bottom_frame = ttk.Frame(
            self.content_frame
        )

        self.bottom_frame.pack(
            fill="x",
            padx=20,
            pady=15
        )

        self.return_button = ttk.Button(
            self.bottom_frame,
            text=t("return"),
            command=self.show_return_form
        )

        self.return_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.bottom_frame,
            text=t("back"),
            command=self.show_rentals_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =========================================================
    # ADD / EDIT RENTAL FORM
    # =========================================================

    def show_add_rental_form(self, edit_mode=False):
        """Display the form for adding or editing a rental."""

        self.clear_content()

        if not edit_mode:
            self.selected_rental_id = None

        self.form_frame = ttk.Frame(
            self.content_frame
        )

        self.form_frame.pack(
            fill="both",
            expand=True
        )

        self.form_title = ttk.Label(
            self.form_frame,
            text=t("add_new_rental"),
            style="FormTitle.TLabel"
        )

        self.form_title.pack(
            anchor="w",
            padx=20,
            pady=(10, 10)
        )

        # =====================================================
        # Scrollable area
        # =====================================================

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

        # =====================================================
        # Book
        # =====================================================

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

        # =====================================================
        # Employee
        # =====================================================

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

        # =====================================================
        # Customer
        # =====================================================

        self.create_label(
            self.fields_frame,
            t("customer")
        )

        self.customer_combobox = ttk.Combobox(
            self.fields_frame,
            width=37,
            state="readonly"
        )

        self.customer_combobox["values"] = get_customer_names()

        self.customer_combobox.pack(
            anchor="w",
            padx=20,
            pady=(3, 8)
        )

        # =====================================================
        # Borrow Date
        # =====================================================

        self.create_label(
            self.fields_frame,
            t("borrow_date")
        )

        self.borrow_date_frame = ttk.Frame(
            self.fields_frame
        )

        self.borrow_date_frame.pack(
            anchor="w",
            padx=20,
            pady=(3, 8)
        )

        self.borrow_day_combobox = ttk.Combobox(
            self.borrow_date_frame,
            width=8,
            state="readonly",
            values=get_days()
        )

        self.borrow_day_combobox.pack(
            side="left",
            padx=(0, 5)
        )

        self.borrow_month_combobox = ttk.Combobox(
            self.borrow_date_frame,
            width=13,
            state="readonly",
            values=get_months()
        )

        self.borrow_month_combobox.pack(
            side="left",
            padx=5
        )

        self.borrow_year_combobox = ttk.Combobox(
            self.borrow_date_frame,
            width=8,
            state="readonly",
            values=get_years()
        )

        self.borrow_year_combobox.pack(
            side="left",
            padx=5
        )

        today_day, today_month, today_year = get_today_values()

        self.borrow_day_combobox.set(today_day)
        self.borrow_month_combobox.set(today_month)
        self.borrow_year_combobox.set(today_year)

        # =====================================================
        # Rental Period
        # =====================================================

        self.create_label(
            self.fields_frame,
            t("rental_period_days")
        )

        self.rental_period_entry = self.create_entry(
            self.fields_frame
        )

        # =====================================================
        # Borrow Price
        # =====================================================

        self.create_label(
            self.fields_frame,
            t("borrow_price")
        )

        self.borrow_price_entry = self.create_entry(
            self.fields_frame
        )

        # =====================================================
        # Quantity
        # =====================================================

        self.create_label(
            self.fields_frame,
            t("quantity")
        )

        self.quantity_entry = self.create_entry(
            self.fields_frame
        )

        # =====================================================
        # Buttons
        # =====================================================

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
            command=self.save_rental
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_rentals_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =========================================================
    # SAVE RENTAL
    # =========================================================

    def save_rental(self):
        """Validate and save a new or edited rental."""

        book_name = self.book_combobox.get().strip()
        employee_name = self.employee_combobox.get().strip()
        customer_name = self.customer_combobox.get().strip()

        borrow_day = self.borrow_day_combobox.get().strip()
        borrow_month = self.borrow_month_combobox.get().strip()
        borrow_year = self.borrow_year_combobox.get().strip()

        rental_period = self.rental_period_entry.get().strip()
        borrow_price = self.borrow_price_entry.get().strip()
        quantity = self.quantity_entry.get().strip()

        if book_name == "":
            messagebox.showwarning(
                t("warning"),
                t("please_select_a_book")
            )
            return

        if employee_name == "":
            messagebox.showwarning(
                t("warning"),
                t("please_select_an_employee")
            )
            return

        if customer_name == "":
            messagebox.showwarning(
                t("warning"),
                t("please_select_a_customer")
            )
            return

        if (
            borrow_day == "" or
            borrow_month == "" or
            borrow_year == ""
        ):
            messagebox.showwarning(
                t("warning"),
                t("please_select_borrow_date")
            )
            return

        if rental_period == "":
            messagebox.showwarning(
                t("warning"),
                t("please_enter_rental_period")
            )
            return

        if borrow_price == "":
            messagebox.showwarning(
                t("warning"),
                t("please_enter_borrow_price")
            )
            return

        if quantity == "":
            messagebox.showwarning(
                t("warning"),
                t("please_enter_quantity")
            )
            return

        borrow_date = build_date(
            borrow_day,
            borrow_month,
            borrow_year
        )

        if borrow_date is None:
            messagebox.showwarning(
                t("warning"),
                t("please_select_a_valid_borrow_date")
            )
            return

        try:
            rental_period = int(
                rental_period
            )

            borrow_price = float(
                borrow_price
            )

            quantity = int(
                quantity
            )

        except ValueError:
            messagebox.showwarning(
                t("warning"),
                t("period_and_quantity_must_be_integers")
            )
            return

        if rental_period <= 0:
            messagebox.showwarning(
                t("warning"),
                t("rental_period_must_be_greater_than_zero")
            )
            return

        if borrow_price < 0:
            messagebox.showwarning(
                t("warning"),
                t("borrow_price_cannot_be_negative")
            )
            return

        if quantity <= 0:
            messagebox.showwarning(
                t("warning"),
                t("quantity_must_be_greater_than_zero")
            )
            return

        borrow_date_object = datetime.strptime(
            borrow_date,
            "%Y-%m-%d"
        )

        due_date_object = (
            borrow_date_object +
            timedelta(days=rental_period)
        )

        due_date = due_date_object.strftime(
            "%Y-%m-%d"
        )

        if self.selected_rental_id is None:

            result = add_rental(
                book_name,
                employee_name,
                customer_name,
                borrow_date,
                due_date,
                borrow_price,
                quantity
            )

            if result is False:
                messagebox.showwarning(
                    t("warning"),
                    t("not_enough_books_available")
                )
                return

            messagebox.showinfo(
                t("success"),
                t("rental_added_successfully")
            )

        else:

            result = update_rental(
                self.selected_rental_id,
                book_name,
                employee_name,
                customer_name,
                borrow_date,
                due_date,
                borrow_price,
                quantity
            )

            if result is False:
                messagebox.showwarning(
                    t("warning"),
                    t("not_enough_books_available")
                )
                return

            messagebox.showinfo(
                t("success"),
                t("rental_updated_successfully")
            )

        self.selected_rental_id = None

        # بعد الإضافة أو التعديل، الإيجار يكون نشطًا (غير مُرجَع بعد)،
        # لذا نعرض "الإيجارات النشطة" مباشرة بدل الجدول الرئيسي الذي
        # يعرض الإيجارات المُرجَعة فقط - وإلا فلن يظهر الإيجار الذي
        # أضفتِه أو عدّلتِه للتو في الجدول الذي تنتقلين إليه.
        self.show_active_rentals()

    # =========================================================
    # SELECT RENTAL
    # =========================================================

    def select_rental(self, event):
        """Store the ID of the selected rental."""

        selected = event.widget.selection()

        if selected:
            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_rental_id = values[0]

    # =========================================================
    # EDIT RENTAL
    # =========================================================

    def show_edit_rental_form(self):
        """Display the selected active rental in the edit form."""

        if self.selected_rental_id is None:
            messagebox.showwarning(
                t("edit_rental"),
                t("please_select_a_rental_first")
            )
            return

        rental = get_rental_by_id(
            self.selected_rental_id
        )

        if rental is None:
            messagebox.showwarning(
                t("edit_rental"),
                t("rental_not_found")
            )
            return

        if rental[6] is not None and rental[6] != "":
            messagebox.showwarning(
                t("edit_rental"),
                t("completed_rentals_cannot_be_edited")
            )
            return

        book = get_book_by_id(
            rental[1]
        )

        employee = get_employee_by_id(
            rental[2]
        )

        customer = get_customer_by_id(
            rental[3]
        )

        if (
            book is None or
            employee is None or
            customer is None
        ):
            self.selected_rental_id = None

            messagebox.showwarning(
                t("edit_rental"),
                t("rental_not_found")
            )

            return

        self.show_add_rental_form(
            edit_mode=True
        )

        self.form_title.config(
            text=t("edit_rental")
        )

        self.book_combobox.set(
            book[0]
        )

        self.employee_combobox.set(
            employee[1]
        )

        self.customer_combobox.set(
            customer[1]
        )

        # =====================================================
        # Borrow Date
        # =====================================================

        year, month_number, day = rental[4].split("-")

        month_number = int(
            month_number
        )

        months = get_months()

        self.borrow_day_combobox.set(
            str(int(day))
        )

        self.borrow_month_combobox.set(
            months[month_number - 1]
        )

        self.borrow_year_combobox.set(
            year
        )

        # =====================================================
        # Rental Period
        # =====================================================

        borrow_date = datetime.strptime(
            rental[4],
            "%Y-%m-%d"
        )

        due_date = datetime.strptime(
            rental[5],
            "%Y-%m-%d"
        )

        rental_period = (
            due_date - borrow_date
        ).days

        self.rental_period_entry.insert(
            0,
            rental_period
        )

        self.borrow_price_entry.insert(
            0,
            rental[7]
        )

        self.quantity_entry.insert(
            0,
            rental[8]
        )

    # =========================================================
    # RETURN FORM
    # =========================================================

    def show_return_form(self):
        """Display the form for returning the selected rental."""

        if self.selected_rental_id is None:
            messagebox.showwarning(
                t("return_rental"),
                t("please_select_an_active_rental_first")
            )
            return

        rental = get_rental_by_id(
            self.selected_rental_id
        )

        if rental is None:
            messagebox.showwarning(
                t("return_rental"),
                t("rental_not_found")
            )
            return

        if rental[6] is not None and rental[6] != "":
            messagebox.showwarning(
                t("return_rental"),
                t("this_rental_has_already_been_returned")
            )
            return

        self.clear_content()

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
            text=t("return_rental"),
            style="FormTitle.TLabel"
        )

        self.form_title.pack(
            anchor="w",
            pady=(0, 20)
        )

        # =====================================================
        # Return Date
        # =====================================================

        self.create_label(
            self.form_frame,
            t("return_date")
        )

        self.return_date_frame = ttk.Frame(
            self.form_frame
        )

        self.return_date_frame.pack(
            anchor="w",
            padx=20,
            pady=(3, 8)
        )

        self.return_day_combobox = ttk.Combobox(
            self.return_date_frame,
            width=8,
            state="readonly",
            values=get_days()
        )

        self.return_day_combobox.pack(
            side="left",
            padx=(0, 5)
        )

        self.return_month_combobox = ttk.Combobox(
            self.return_date_frame,
            width=13,
            state="readonly",
            values=get_months()
        )

        self.return_month_combobox.pack(
            side="left",
            padx=5
        )

        self.return_year_combobox = ttk.Combobox(
            self.return_date_frame,
            width=8,
            state="readonly",
            values=get_years()
        )

        self.return_year_combobox.pack(
            side="left",
            padx=5
        )

        today_day, today_month, today_year = get_today_values()

        self.return_day_combobox.set(
            today_day
        )

        self.return_month_combobox.set(
            today_month
        )

        self.return_year_combobox.set(
            today_year
        )

        # =====================================================
        # Buttons
        # =====================================================

        self.buttons_frame = ttk.Frame(
            self.form_frame
        )

        self.buttons_frame.pack(
            fill="x",
            pady=20
        )

        self.confirm_return_button = ttk.Button(
            self.buttons_frame,
            text=t("confirm_return"),
            width=15,
            command=self.confirm_return
        )

        self.confirm_return_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_active_rentals
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =========================================================
    # CONFIRM RETURN
    # =========================================================

    def confirm_return(self):
        """Validate and confirm the return of the selected rental."""

        return_day = self.return_day_combobox.get().strip()
        return_month = self.return_month_combobox.get().strip()
        return_year = self.return_year_combobox.get().strip()

        if (
            return_day == "" or
            return_month == "" or
            return_year == ""
        ):
            messagebox.showwarning(
                t("warning"),
                t("please_select_return_date")
            )
            return

        return_date = build_date(
            return_day,
            return_month,
            return_year
        )

        if return_date is None:
            messagebox.showwarning(
                t("warning"),
                t("please_select_a_valid_return_date")
            )
            return

        result = return_rental(
            self.selected_rental_id,
            return_date
        )

        if result is False:
            messagebox.showwarning(
                t("warning"),
                t("unable_to_return_this_rental")
            )
            return

        messagebox.showinfo(
            t("success"),
            t("rental_returned_successfully")
        )

        self.selected_rental_id = None

        self.show_rentals_table()

    # =========================================================
    # DELETE RENTAL
    # =========================================================

    def delete_selected_rental(self):
        """Delete the selected active rental after confirmation."""

        if self.selected_rental_id is None:
            messagebox.showwarning(
                t("delete_rental"),
                t("please_select_a_rental_first")
            )
            return

        rental = get_rental_by_id(
            self.selected_rental_id
        )

        if rental is None:
            return

        if rental[6] is not None and rental[6] != "":
            messagebox.showwarning(
                t("delete_rental"),
                t("completed_rentals_cannot_be_deleted")
            )
            return

        answer = messagebox.askyesno(
            t("delete_rental"),
            t("are_you_sure_you_want_to_delete_this_rental")
        )

        if answer:

            result = delete_rental(
                self.selected_rental_id
            )

            if result is False:
                messagebox.showwarning(
                    t("delete_rental"),
                    t("unable_to_delete_rental")
                )
                return

            self.selected_rental_id = None

            self.show_rentals_table()

    # =========================================================
    # SEARCH PAGE
    # =========================================================

    def show_search_page(self):
        """Display the rental search page."""

        self.clear_content()

        search_title = ttk.Label(
            self.content_frame,
            text=t("search_rental"),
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
            command=self.search_rentals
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
                "customer",
                "borrow_date",
                "due_date",
                "return_date",
                "borrow_price",
                "quantity"
            ),
            show="headings"
        )

        self.search_table.heading(
            "id",
            text=t("ID")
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
            "customer",
            text=t("customer")
        )

        self.search_table.heading(
            "borrow_date",
            text=t("borrow_date")
        )

        self.search_table.heading(
            "due_date",
            text=t("due_date")
        )

        self.search_table.heading(
            "return_date",
            text=t("return_date")
        )

        self.search_table.heading(
            "borrow_price",
            text=t("borrow_price")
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
            width=220
        )

        self.search_table.column(
            "employee",
            width=160
        )

        self.search_table.column(
            "customer",
            width=160
        )

        self.search_table.column(
            "borrow_date",
            width=120,
            anchor="center"
        )

        self.search_table.column(
            "due_date",
            width=120,
            anchor="center"
        )

        self.search_table.column(
            "return_date",
            width=120,
            anchor="center"
        )

        self.search_table.column(
            "borrow_price",
            width=120,
            anchor="center"
        )

        self.search_table.column(
            "quantity",
            width=90,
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
            self.select_rental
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
            command=self.show_rentals_table
        )

        cancel_button.pack(
            side="right"
        )

    # =========================================================
    # SEARCH
    # =========================================================

    def search_rentals(self):
        """Search for rentals by book title and display the results."""

        book_title = self.search_entry.get().strip()

        if book_title == "":
            messagebox.showwarning(
                t("search"),
                t("please_enter_a_book_title")
            )
            return

        rentals = search_rentals(
            book_title
        )

        for item in self.search_table.get_children():
            self.search_table.delete(
                item
            )

        for rental in rentals:
            self.search_table.insert(
                "",
                "end",
                values=rental
            )

    # =========================================================
    # HELPER: LABEL
    # =========================================================

    def create_label(self, parent, text):
        """Create and display a form field label."""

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

    # =========================================================
    # HELPER: ENTRY
    # =========================================================

    def create_entry(self, parent):
        """Create and display a form entry widget."""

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
