import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

from models.customers import (
    add_customer,
    get_all_customers,
    update_customer,
    delete_customer,
    search_customers,
    get_customer_by_id
)

from translations import t


class CustomersView:

    def __init__(self, parent):
        """Initialize the customers view and display the customers table."""

        self.parent = parent
        self.selected_customer_id = None

        self.create_layout()
        self.show_customers_table()

    # =====================================================
    # Layout
    # =====================================================

    def create_layout(self):
        """Create the main layout of the customers view."""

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
            text=t("customers"),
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
            text=t("add_customer"),
            command=self.show_add_customer_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_customer_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_customer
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
    # Customers Table
    # =====================================================

    def show_customers_table(self):
        """Display all customers in the customers table."""

        # نعيد تصفير التحديد هنا دائمًا (نفس إصلاح authors_view.py/books_view.py)
        self.selected_customer_id = None

        self.clear_content()

        customers = get_all_customers()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.customers_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "name",
                "phone_number",
                "email",
                "address"
            ),
            show="headings"
        )

        self.customers_table.heading(
            "id",
            text="ID"
        )

        self.customers_table.heading(
            "name",
            text=t("name")
        )

        self.customers_table.heading(
            "phone_number",
            text=t("phone_number")
        )

        self.customers_table.heading(
            "email",
            text=t("email")
        )

        self.customers_table.heading(
            "address",
            text=t("address")
        )

        self.customers_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.customers_table.column(
            "name",
            width=250,
            anchor="w"
        )

        self.customers_table.column(
            "phone_number",
            width=180,
            anchor="w"
        )

        self.customers_table.column(
            "email",
            width=250,
            anchor="w"
        )

        self.customers_table.column(
            "address",
            width=300,
            anchor="w"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.customers_table.yview
        )

        self.customers_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.customers_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for customer in customers:

            self.customers_table.insert(
                "",
                "end",
                values=customer
            )

        self.customers_table.bind(
            "<<TreeviewSelect>>",
            self.select_customer
        )

    # =====================================================
    # Add Customer Form
    # =====================================================

    def show_add_customer_form(self, edit_mode=False):
        """Display the form for adding or editing a customer."""

        self.clear_content()

        if not edit_mode:
            self.selected_customer_id = None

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
            text=t("add_new_customer"),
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
        # Phone Number
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("phone_number")
        )

        self.phone_entry = self.create_entry(
            self.fields_frame
        )

        # -------------------------------------------------
        # Email
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("email")
        )

        self.email_entry = self.create_entry(
            self.fields_frame
        )

        # -------------------------------------------------
        # Address
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("address")
        )

        self.address_entry = self.create_entry(
            self.fields_frame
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
            command=self.save_customer
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_customers_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =====================================================
    # Edit Customer
    # =====================================================

    def show_edit_customer_form(self):
        """Display the selected customer data in the edit form."""

        if self.selected_customer_id is None:

            messagebox.showwarning(
                t("edit_customer"),
                t("please_select_customer")
            )

            return

        customer = get_customer_by_id(
            self.selected_customer_id
        )

        if customer is None:

            self.selected_customer_id = None

            messagebox.showwarning(
                t("edit_customer"),
                t("please_select_customer")
            )

            return

        self.show_add_customer_form(
            edit_mode=True
        )

        self.form_title.config(
            text=t("edit_customer")
        )

        self.name_entry.insert(
            0,
            customer[1]
        )

        self.phone_entry.insert(
            0,
            customer[2] or ""
        )

        self.email_entry.insert(
            0,
            customer[3] or ""
        )

        self.address_entry.insert(
            0,
            customer[4] or ""
        )

    # =====================================================
    # Save Customer
    # =====================================================

    def save_customer(self):
        """Validate and save the current customer data."""

        name = self.name_entry.get().strip()
        phone_number = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        address = self.address_entry.get().strip()

        if name == "":

            messagebox.showwarning(
                t("warning"),
                t("please_enter_customer_name")
            )

            return

        if self.selected_customer_id is None:

            add_customer(
                name,
                phone_number,
                email,
                address
            )

            messagebox.showinfo(
                t("success"),
                t("customer_added_successfully")
            )

        else:

            update_customer(
                self.selected_customer_id,
                name,
                phone_number,
                email,
                address
            )

            messagebox.showinfo(
                t("success"),
                t("customer_updated_successfully")
            )

        self.selected_customer_id = None

        self.show_customers_table()

    # =====================================================
    # Select Customer
    # =====================================================

    def select_customer(self, event):
        """Store the ID of the selected customer."""

        selected = event.widget.selection()

        if selected:

            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_customer_id = values[0]

    # =====================================================
    # Delete Customer
    # =====================================================

    def delete_selected_customer(self):
        """Delete the selected customer after confirmation."""

        if self.selected_customer_id is None:
            return

        answer = messagebox.askyesno(
            t("delete_customer"),
            t("delete_customer_confirmation")
        )

        if answer:

            try:
                delete_customer(
                    self.selected_customer_id
                )

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    t("delete_customer"),
                    t("customer_has_records_cannot_delete")
                )

                return

            self.selected_customer_id = None

            self.show_customers_table()

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):
        """Display the customer search page."""

        self.clear_content()

        search_name = ttk.Label(
            self.content_frame,
            text=t("search_customer_title"),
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
            command=self.search_customers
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
                "Phone Number",
                "Email",
                "Address"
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
            "Phone Number",
            text=t("phone_number")
        )

        self.search_table.heading(
            "Email",
            text=t("email")
        )

        self.search_table.heading(
            "Address",
            text=t("address")
        )

        self.search_table.column(
            "ID",
            width=10,
            anchor="center"
        )

        self.search_table.column(
            "Name",
            width=250,
            anchor="w"
        )

        self.search_table.column(
            "Phone Number",
            width=180,
            anchor="w"
        )

        self.search_table.column(
            "Email",
            width=250,
            anchor="w"
        )

        self.search_table.column(
            "Address",
            width=300,
            anchor="w"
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
            self.select_customer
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
            command=self.show_customers_table
        )

        cancel_button.pack(
            side="right"
        )

    # =====================================================
    # Search Customers
    # =====================================================

    def search_customers(self):
        """Search for customers by name and display the results."""

        name = self.search_entry.get().strip()

        if name == "":

            messagebox.showwarning(
                t("search"),
                t("please_enter_customer_search")
            )

            return

        customers = search_customers(name)

        for item in self.search_table.get_children():

            self.search_table.delete(item)

        for customer in customers:

            self.search_table.insert(
                "",
                "end",
                values=customer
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
