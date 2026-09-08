import tkinter as tk
from tkinter import ttk, messagebox

from models.date_helper import (
    get_days,
    get_months,
    get_years,
    build_date,
    get_today_values
)

from models.sales import (
    add_sale,
    get_all_sales,
    delete_sale,
    search_sales as search_sales_model,
    update_sale,
    get_sale_by_id
)

from models.book import (
    get_book_names,
    get_book_id,
    get_book_by_id
)

from models.employees import (
    get_employee_names,
    get_employee_id,
    get_employee_by_id
)

from models.customers import (
    get_customer_names,
    get_customer_id,
    get_customer_by_id
)

from translations import t


class SalesView:

    def __init__(self, parent):
        """Initialize the sales view and display the sales table."""

        self.parent = parent
        self.selected_sale_id = None

        self.create_layout()
        self.show_sales_table()

    # =========================================================
    # MAIN LAYOUT
    # =========================================================

    def create_layout(self):
        """Create the main layout of the sales view."""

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
            text=t("sales"),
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
            text=t("add_sale"),
            command=self.show_add_sale_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_sale_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_sale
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
    # SALES TABLE
    # =========================================================

    def show_sales_table(self):
        """Display all sales in the sales table."""

        self.clear_content()

        self.selected_sale_id = None

        sales = get_all_sales()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.sales_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "book",
                "employee",
                "customer",
                "sold_price",
                "sale_date",
                "quantity"
            ),
            show="headings"
        )

        self.sales_table.heading(
            "id",
            text=t("ID")
        )

        self.sales_table.heading(
            "book",
            text=t("book")
        )

        self.sales_table.heading(
            "employee",
            text=t("employee")
        )

        self.sales_table.heading(
            "customer",
            text=t("customer")
        )

        self.sales_table.heading(
            "sold_price",
            text=t("sold_price")
        )

        self.sales_table.heading(
            "sale_date",
            text=t("sale_date")
        )

        self.sales_table.heading(
            "quantity",
            text=t("quantity")
        )

        self.sales_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.sales_table.column(
            "book",
            width=250,
            anchor="w"
        )

        self.sales_table.column(
            "employee",
            width=180,
            anchor="w"
        )

        self.sales_table.column(
            "customer",
            width=180,
            anchor="w"
        )

        self.sales_table.column(
            "sold_price",
            width=130,
            anchor="center"
        )

        self.sales_table.column(
            "sale_date",
            width=150,
            anchor="center"
        )

        self.sales_table.column(
            "quantity",
            width=100,
            anchor="center"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.sales_table.yview
        )

        self.sales_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.sales_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for sale in sales:
            self.sales_table.insert(
                "",
                "end",
                values=sale
            )

        self.sales_table.bind(
            "<<TreeviewSelect>>",
            self.select_sale
        )

    # =========================================================
    # ADD / EDIT SALE FORM
    # =========================================================

    def show_add_sale_form(self, edit_mode=False):
        """Display the form for adding or editing a sale."""

        self.clear_content()

        if not edit_mode:
            self.selected_sale_id = None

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
            text=t("add_new_sale"),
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
        # Sold Price
        # =====================================================

        self.create_label(
            self.fields_frame,
            t("sold_price")
        )

        self.sold_price_entry = self.create_entry(
            self.fields_frame
        )

        # =====================================================
        # Sale Date
        # =====================================================

        self.create_label(
            self.fields_frame,
            t("sale_date")
        )

        self.date_frame = ttk.Frame(
            self.fields_frame
        )

        self.date_frame.pack(
            anchor="w",
            padx=20,
            pady=(3, 8)
        )

        self.day_combobox = ttk.Combobox(
            self.date_frame,
            width=8,
            state="readonly"
        )

        self.day_combobox["values"] = get_days()

        self.day_combobox.pack(
            side="left",
            padx=(0, 5)
        )

        self.month_combobox = ttk.Combobox(
            self.date_frame,
            width=12,
            state="readonly"
        )

        self.month_combobox["values"] = get_months()

        self.month_combobox.pack(
            side="left",
            padx=5
        )

        self.year_combobox = ttk.Combobox(
            self.date_frame,
            width=8,
            state="readonly"
        )

        self.year_combobox["values"] = get_years()

        self.year_combobox.pack(
            side="left",
            padx=(5, 0)
        )

        today_day, today_month, today_year = get_today_values()

        self.day_combobox.set(
            today_day
        )

        self.month_combobox.set(
            today_month
        )

        self.year_combobox.set(
            today_year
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
            pady=20
        )

        self.save_button = ttk.Button(
            self.buttons_frame,
            text=t("save"),
            width=12,
            command=self.save_sale
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_sales_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =========================================================
    # SAVE SALE
    # =========================================================

    def save_sale(self):
        """Validate and save a new or edited sale."""

        book_name = self.book_combobox.get().strip()
        employee_name = self.employee_combobox.get().strip()
        customer_name = self.customer_combobox.get().strip()

        sold_price = self.sold_price_entry.get().strip()
        day = self.day_combobox.get()
        month = self.month_combobox.get()
        year = self.year_combobox.get()

        sale_date = build_date(
            day,
            month,
            year
        )

        quantity = self.quantity_entry.get().strip()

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

        if customer_name == "":
            messagebox.showwarning(
                t("warning"),
                t("please_select_customer")
            )
            return

        if sold_price == "":
            messagebox.showwarning(
                t("warning"),
                t("please_enter_sold_price")
            )
            return

        if sale_date is None:
            messagebox.showwarning(
                t("warning"),
                t("please_select_valid_date")
            )
            return

        if quantity == "":
            messagebox.showwarning(
                t("warning"),
                t("please_enter_quantity")
            )
            return

        try:
            sold_price = float(
                sold_price
            )

            quantity = int(
                quantity
            )

        except ValueError:
            messagebox.showwarning(
                t("warning"),
                t("price_quantity_invalid")
            )
            return

        if quantity <= 0:
            messagebox.showwarning(
                t("warning"),
                t("quantity_greater_zero")
            )
            return

        if sold_price < 0:
            messagebox.showwarning(
                t("warning"),
                t("sold_price_cannot_be_negative")
            )
            return

        # نتحقق من وجود الكتاب/الموظف/العميل فعليًا هنا (بدل الاعتماد
        # فقط على القيمة False المُرجعة من add_sale/update_sale، التي
        # قد تعني أيضًا "كمية غير كافية" - هذا يضمن أن رسالة
        # "الكمية غير كافية" لاحقًا تكون دقيقة فعلاً)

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

        if get_customer_id(customer_name) is None:
            messagebox.showwarning(
                t("warning"),
                t("please_select_customer")
            )
            return

        if self.selected_sale_id is None:

            result = add_sale(
                book_name,
                employee_name,
                customer_name,
                sold_price,
                sale_date,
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
                t("sale_added_successfully")
            )

        else:

            result = update_sale(
                self.selected_sale_id,
                book_name,
                employee_name,
                customer_name,
                sold_price,
                sale_date,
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
                t("sale_updated_successfully")
            )

        self.selected_sale_id = None

        self.show_sales_table()

    # =========================================================
    # SELECT SALE
    # =========================================================

    def select_sale(self, event):
        """Store the ID of the selected sale."""

        selected = event.widget.selection()

        if selected:
            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_sale_id = values[0]

    # =========================================================
    # EDIT SALE
    # =========================================================

    def show_edit_sale_form(self):
        """Display the selected sale in the edit form."""

        if self.selected_sale_id is None:
            messagebox.showwarning(
                t("edit_sale"),
                t("please_select_sale")
            )
            return

        sale = get_sale_by_id(
            self.selected_sale_id
        )

        if sale is None:
            messagebox.showwarning(
                t("edit_sale"),
                t("sale_not_found")
            )
            return

        book = get_book_by_id(
            sale[1]
        )

        employee = get_employee_by_id(
            sale[2]
        )

        customer = get_customer_by_id(
            sale[3]
        )

        if (
            book is None or
            employee is None or
            customer is None
        ):
            self.selected_sale_id = None

            messagebox.showwarning(
                t("edit_sale"),
                t("sale_not_found")
            )

            return

        self.show_add_sale_form(
            edit_mode=True
        )

        self.form_title.config(
            text=t("edit_sale")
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

        self.sold_price_entry.insert(
            0,
            sale[4]
        )

        # =====================================================
        # Sale Date
        # =====================================================

        sale_date = sale[5]

        if sale_date:

            year, month, day = sale_date.split("-")

            month_names = get_months()

            month_index = int(month) - 1

            if 0 <= month_index < len(month_names):

                self.month_combobox.set(
                    month_names[month_index]
                )

            self.day_combobox.set(
                str(int(day))
            )

            self.year_combobox.set(
                year
            )

        self.quantity_entry.insert(
            0,
            sale[6]
        )

    # =========================================================
    # DELETE SALE
    # =========================================================

    def delete_selected_sale(self):
        """Delete the selected sale after confirmation."""

        if self.selected_sale_id is None:
            messagebox.showwarning(
                t("delete_sale"),
                t("please_select_sale")
            )
            return

        answer = messagebox.askyesno(
            t("delete_sale"),
            t("confirm_delete_sale")
        )

        if answer:

            result = delete_sale(
                self.selected_sale_id
            )

            if result is False:
                messagebox.showwarning(
                    t("delete_sale"),
                    t("unable_to_delete_sale")
                )
                return

            self.selected_sale_id = None

            self.show_sales_table()

    # =========================================================
    # SEARCH PAGE
    # =========================================================

    def show_search_page(self):
        """Display the sales search page."""

        self.clear_content()

        self.selected_sale_id = None

        search_title = ttk.Label(
            self.content_frame,
            text=t("search_sale"),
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
            command=self.search_sales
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
                "sold_price",
                "sale_date",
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
            "sold_price",
            text=t("sold_price")
        )

        self.search_table.heading(
            "sale_date",
            text=t("sale_date")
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
            "customer",
            width=180,
            anchor="w"
        )

        self.search_table.column(
            "sold_price",
            width=130,
            anchor="center"
        )

        self.search_table.column(
            "sale_date",
            width=150,
            anchor="center"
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
            self.select_sale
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
            command=self.show_sales_table
        )

        cancel_button.pack(
            side="right"
        )

    # =========================================================
    # SEARCH
    # =========================================================

    def search_sales(self):
        """Search for sales by book title and display the results."""

        book_title = self.search_entry.get().strip()

        if book_title == "":
            messagebox.showwarning(
                t("search"),
                t("please_enter_book_title")
            )
            return

        sales = search_sales_model(
            book_title
        )

        for item in self.search_table.get_children():
            self.search_table.delete(
                item
            )

        for sale in sales:
            self.search_table.insert(
                "",
                "end",
                values=sale
            )

    # =========================================================
    # HELPER: LABEL
    # =========================================================

    def create_label(
        self,
        parent,
        text
    ):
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

    def create_entry(
        self,
        parent
    ):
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
