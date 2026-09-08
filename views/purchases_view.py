from tkinter import ttk, messagebox

from translations import t

from models.purchases import (
    add_purchase,
    get_all_purchases,
    update_purchase,
    delete_purchase,
    search_purchases as search_purchases_model,
    get_purchase_by_id
)

from models.book import (
    get_book_names,
    get_book_id,
    get_book_by_id
)

from models.publishers import (
    get_publisher_names,
    get_publisher_id,
    get_publisher_by_id
)

from models.employees import (
    get_employee_names,
    get_employee_id,
    get_employee_by_id
)

from models.date_helper import (
    get_days,
    get_months,
    get_years,
    get_today_values,
    build_date
)


class PurchasesView:

    def __init__(self, parent):
        """Initialize the purchases view and display the purchases table."""

        self.parent = parent
        self.selected_purchase_id = None

        self.create_layout()
        self.show_purchases_table()

    # =====================================================
    # Layout
    # =====================================================

    def create_layout(self):
        """Create the main layout, toolbar, and content area."""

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
            text=t("purchases"),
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
            text=t("add_purchase"),
            command=self.show_add_purchase_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_purchase_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_purchase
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
    # Clear Content
    # =====================================================

    def clear_content(self):
        """Remove all widgets from the content area."""

        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # =====================================================
    # Purchases Table
    # =====================================================

    def show_purchases_table(self):
        """Display all purchase records in the purchases table."""

        # نعيد تصفير التحديد هنا دائمًا (نفس إصلاح الملفات السابقة)
        self.selected_purchase_id = None

        self.clear_content()

        purchases = get_all_purchases()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.purchases_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "book",
                "publisher",
                "employee",
                "quantity",
                "purchase_date",
                "purchase_price"
            ),
            show="headings"
        )

        self.purchases_table.heading(
            "id",
            text=t("ID")
        )

        self.purchases_table.heading(
            "book",
            text=t("book")
        )

        self.purchases_table.heading(
            "publisher",
            text=t("publisher")
        )

        self.purchases_table.heading(
            "employee",
            text=t("employee")
        )

        self.purchases_table.heading(
            "quantity",
            text=t("quantity")
        )

        self.purchases_table.heading(
            "purchase_date",
            text=t("purchase_date")
        )

        self.purchases_table.heading(
            "purchase_price",
            text=t("purchase_price")
        )

        self.purchases_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.purchases_table.column(
            "book",
            width=250,
            anchor="w"
        )

        self.purchases_table.column(
            "publisher",
            width=200,
            anchor="w"
        )

        self.purchases_table.column(
            "employee",
            width=180,
            anchor="w"
        )

        self.purchases_table.column(
            "quantity",
            width=100,
            anchor="center"
        )

        self.purchases_table.column(
            "purchase_date",
            width=150,
            anchor="center"
        )

        self.purchases_table.column(
            "purchase_price",
            width=150,
            anchor="center"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.purchases_table.yview
        )

        self.purchases_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.purchases_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for purchase in purchases:
            self.purchases_table.insert(
                "",
                "end",
                values=purchase
            )

        self.purchases_table.bind(
            "<<TreeviewSelect>>",
            self.select_purchase
        )

    # =====================================================
    # Add Purchase Form
    # =====================================================

    def show_add_purchase_form(self, edit_mode=False):
        """Display the form for adding or editing a purchase."""

        self.clear_content()

        if not edit_mode:
            self.selected_purchase_id = None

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
            text=t("add_new_purchase"),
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
            pady=(0, 5)
        )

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
            pady=(3, 8)
        )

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
            pady=(5, 15)
        )

        self.create_label(
            self.fields_frame,
            t("quantity")
        )

        self.quantity_entry = self.create_entry(
            self.fields_frame
        )

        self.create_label(
            self.fields_frame,
            t("purchase_date")
        )

        self.date_frame = ttk.Frame(
            self.fields_frame
        )

        self.date_frame.pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        self.purchase_day_combobox = ttk.Combobox(
            self.date_frame,
            width=8,
            state="readonly",
            values=get_days()
        )

        self.purchase_day_combobox.pack(
            side="left",
            padx=(0, 5)
        )

        self.purchase_month_combobox = ttk.Combobox(
            self.date_frame,
            width=12,
            state="readonly",
            values=get_months()
        )

        self.purchase_month_combobox.pack(
            side="left",
            padx=5
        )

        self.purchase_year_combobox = ttk.Combobox(
            self.date_frame,
            width=8,
            state="readonly",
            values=get_years()
        )

        self.purchase_year_combobox.pack(
            side="left",
            padx=5
        )

        if not edit_mode:

            day, month, year = get_today_values()

            self.purchase_day_combobox.set(day)
            self.purchase_month_combobox.set(month)
            self.purchase_year_combobox.set(year)

        self.create_label(
            self.fields_frame,
            t("purchase_price")
        )

        self.purchase_price_entry = self.create_entry(
            self.fields_frame
        )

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
            command=self.save_purchase
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_purchases_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =====================================================
    # Helper Functions
    # =====================================================

    def create_label(self, parent, text):
        """Create and display a styled field label."""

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
        """Create and display a standard entry field."""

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

    # =====================================================
    # Save Purchase
    # =====================================================

    def save_purchase(self):
        """Validate and save a new or updated purchase record."""

        book_name = self.book_combobox.get().strip()
        publisher_name = self.publisher_combobox.get().strip()
        employee_name = self.employee_combobox.get().strip()

        quantity = self.quantity_entry.get().strip()

        purchase_price = (
            self.purchase_price_entry
            .get()
            .strip()
        )

        if book_name == "":
            messagebox.showwarning(
                t("warning"),
                t("please_select_book")
            )
            return

        if publisher_name == "":
            messagebox.showwarning(
                t("warning"),
                t("please_select_publisher")
            )
            return

        if employee_name == "":
            messagebox.showwarning(
                t("warning"),
                t("please_select_employee")
            )
            return

        if quantity == "":
            messagebox.showwarning(
                t("warning"),
                t("please_enter_quantity")
            )
            return

        if (
            self.purchase_day_combobox.get() == ""
            or self.purchase_month_combobox.get() == ""
            or self.purchase_year_combobox.get() == ""
        ):
            messagebox.showwarning(
                t("warning"),
                t("please_select_purchase_date")
            )
            return

        if purchase_price == "":
            messagebox.showwarning(
                t("warning"),
                t("please_enter_purchase_price")
            )
            return

        try:
            quantity = int(quantity)
            purchase_price = float(purchase_price)

        except ValueError:
            messagebox.showwarning(
                t("warning"),
                t("quantity_integer_price_number")
            )
            return

        if quantity <= 0:
            messagebox.showwarning(
                t("warning"),
                t("quantity_greater_zero")
            )
            return

        if purchase_price < 0:
            messagebox.showwarning(
                t("warning"),
                t("purchase_price_cannot_be_negative")
            )
            return

        purchase_date = build_date(
            self.purchase_day_combobox.get(),
            self.purchase_month_combobox.get(),
            self.purchase_year_combobox.get()
        )

        if purchase_date is None:
            messagebox.showwarning(
                t("warning"),
                t("please_select_valid_purchase_date")
            )
            return

        book_id = get_book_id(
            book_name
        )

        publisher_id = get_publisher_id(
            publisher_name
        )

        employee_id = get_employee_id(
            employee_name
        )

        if (
            book_id is None
            or publisher_id is None
            or employee_id is None
        ):
            messagebox.showwarning(
                t("warning"),
                t("invalid_book_publisher_employee")
            )
            return

        # -------------------------------------------------
        # Add
        # -------------------------------------------------

        if self.selected_purchase_id is None:

            result = add_purchase(
                book_id,
                publisher_id,
                employee_id,
                quantity,
                purchase_date,
                purchase_price
            )

            if not result:
                messagebox.showwarning(
                    t("warning"),
                    t("purchase_not_added")
                )
                return

            messagebox.showinfo(
                t("success"),
                t("purchase_added_successfully")
            )

        # -------------------------------------------------
        # Update
        # -------------------------------------------------

        else:

            result = update_purchase(
                self.selected_purchase_id,
                book_id,
                publisher_id,
                employee_id,
                quantity,
                purchase_date,
                purchase_price
            )

            if not result:
                messagebox.showwarning(
                    t("warning"),
                    t("purchase_not_updated")
                )
                return

            messagebox.showinfo(
                t("success"),
                t("purchase_updated_successfully")
            )

        self.selected_purchase_id = None

        self.show_purchases_table()

    # =====================================================
    # Select Purchase
    # =====================================================

    def select_purchase(self, event):
        """Store the ID of the selected purchase record."""

        selected = event.widget.selection()

        if selected:

            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_purchase_id = values[0]

    # =====================================================
    # Edit Purchase
    # =====================================================

    def show_edit_purchase_form(self):
        """Load the selected purchase and display it in the edit form."""

        if self.selected_purchase_id is None:

            messagebox.showwarning(
                t("edit_purchase"),
                t("please_select_purchase")
            )

            return

        purchase = get_purchase_by_id(
            self.selected_purchase_id
        )

        if purchase is None:

            messagebox.showwarning(
                t("warning"),
                t("purchase_not_found")
            )

            self.selected_purchase_id = None

            return

        book = get_book_by_id(
            purchase[1]
        )

        publisher = get_publisher_by_id(
            purchase[2]
        )

        employee = get_employee_by_id(
            purchase[3]
        )

        if (
            book is None
            or publisher is None
            or employee is None
        ):

            messagebox.showwarning(
                t("warning"),
                t("purchase_related_data_not_found")
            )

            self.selected_purchase_id = None

            return

        self.show_add_purchase_form(
            edit_mode=True
        )

        self.book_combobox.set(
            book[0]
        )

        self.publisher_combobox.set(
            publisher[1]
        )

        self.employee_combobox.set(
            employee[1]
        )

        self.quantity_entry.insert(
            0,
            purchase[4]
        )

        purchase_date = purchase[5]

        try:

            year, month, day = purchase_date.split("-")

            self.purchase_year_combobox.set(
                year
            )

            month_names = get_months()

            month_index = int(month) - 1

            if 0 <= month_index < len(month_names):

                self.purchase_month_combobox.set(
                    month_names[month_index]
                )

            self.purchase_day_combobox.set(
                str(int(day))
            )

        except (ValueError, TypeError):

            messagebox.showwarning(
                t("warning"),
                t("the_purchase_date_is_invalid")
            )

        self.purchase_price_entry.insert(
            0,
            purchase[6]
        )

        self.form_title.config(
            text=t("edit_purchase")
        )

    # =====================================================
    # Delete Purchase
    # =====================================================

    def delete_selected_purchase(self):
        """Delete the selected purchase after user confirmation."""

        if self.selected_purchase_id is None:

            messagebox.showwarning(
                t("delete_purchase"),
                t("please_select_purchase")
            )

            return

        answer = messagebox.askyesno(
            t("delete_purchase"),
            t("delete_purchase_confirmation")
        )

        if answer:

            result = delete_purchase(
                self.selected_purchase_id
            )

            if not result:
                messagebox.showwarning(
                    t("warning"),
                    t("purchase_not_deleted")
                )
                return

            self.selected_purchase_id = None

            self.show_purchases_table()

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):
        """Display the purchase search interface."""

        self.clear_content()

        self.search_entry = ttk.Entry(
            self.content_frame,
            width=40
        )

        search_title = ttk.Label(
            self.content_frame,
            text=t("search_purchase"),
            style="FormTitle.TLabel"
        )

        search_title.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.search_entry.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

        find_button = ttk.Button(
            self.content_frame,
            text=t("search"),
            command=self.search_purchases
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
                "publisher",
                "employee",
                "quantity",
                "purchase_date",
                "purchase_price"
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
            "publisher",
            text=t("publisher")
        )

        self.search_table.heading(
            "employee",
            text=t("employee")
        )

        self.search_table.heading(
            "quantity",
            text=t("quantity")
        )

        self.search_table.heading(
            "purchase_date",
            text=t("purchase_date")
        )

        self.search_table.heading(
            "purchase_price",
            text=t("purchase_price")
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
            "publisher",
            width=200,
            anchor="w"
        )

        self.search_table.column(
            "employee",
            width=180,
            anchor="w"
        )

        self.search_table.column(
            "quantity",
            width=100,
            anchor="center"
        )

        self.search_table.column(
            "purchase_date",
            width=150,
            anchor="center"
        )

        self.search_table.column(
            "purchase_price",
            width=150,
            anchor="center"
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
            command=self.show_purchases_table
        )

        cancel_button.pack(
            side="right"
        )

        self.search_table.bind(
            "<<TreeviewSelect>>",
            self.select_purchase
        )

    # =====================================================
    # Search Purchases
    # =====================================================

    def search_purchases(self):
        """Search for purchases by book title and display the results."""

        book_title = self.search_entry.get().strip()

        if book_title == "":

            messagebox.showwarning(
                t("search"),
                t("please_enter_book_title")
            )

            return

        purchases = search_purchases_model(
            book_title
        )

        for item in self.search_table.get_children():

            self.search_table.delete(
                item
            )

        for purchase in purchases:

            self.search_table.insert(
                "",
                "end",
                values=purchase
            )
