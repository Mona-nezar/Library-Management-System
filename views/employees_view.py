import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

from models.employees import (
    add_employee,
    get_all_employees,
    update_employee,
    delete_employee,
    search_employees,
    get_employee_by_id
)

from models.date_helper import (
    get_days,
    get_months,
    get_years,
    build_date,
    get_today_values
)

from translations import t


class EmployeesView:

    def __init__(self, parent):
        """Initialize the employees view and display the employees table."""

        self.parent = parent
        self.selected_employee_id = None

        self.create_layout()
        self.show_employees_table()

    # =====================================================
    # Layout
    # =====================================================

    def create_layout(self):
        """Create the main layout of the employees view."""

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
            text=t("employees"),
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
            text=t("add_employee"),
            command=self.show_add_employee_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_employee_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_employee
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
    # Employees Table
    # =====================================================

    def show_employees_table(self):
        """Display all employees in the employees table."""

        # نعيد تصفير التحديد هنا دائمًا (نفس إصلاح الملفات السابقة)
        self.selected_employee_id = None

        self.clear_content()

        employees = get_all_employees()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.employees_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "name",
                "job_title",
                "phone_number",
                "address",
                "email",
                "hire_date"
            ),
            show="headings"
        )

        self.employees_table.heading(
            "id",
            text="ID"
        )

        self.employees_table.heading(
            "name",
            text=t("name")
        )

        self.employees_table.heading(
            "job_title",
            text=t("job_title")
        )

        self.employees_table.heading(
            "phone_number",
            text=t("phone_number")
        )

        self.employees_table.heading(
            "address",
            text=t("address")
        )

        self.employees_table.heading(
            "email",
            text=t("email")
        )

        self.employees_table.heading(
            "hire_date",
            text=t("hire_date")
        )

        self.employees_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.employees_table.column(
            "name",
            width=200,
            anchor="w"
        )

        self.employees_table.column(
            "job_title",
            width=180,
            anchor="w"
        )

        self.employees_table.column(
            "phone_number",
            width=160,
            anchor="w"
        )

        self.employees_table.column(
            "address",
            width=250,
            anchor="w"
        )

        self.employees_table.column(
            "email",
            width=250,
            anchor="w"
        )

        self.employees_table.column(
            "hire_date",
            width=130,
            anchor="center"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.employees_table.yview
        )

        self.employees_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.employees_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for employee in employees:
            self.employees_table.insert(
                "",
                "end",
                values=employee
            )

        self.employees_table.bind(
            "<<TreeviewSelect>>",
            self.select_employee
        )

    # =====================================================
    # Add Employee Form
    # =====================================================

    def show_add_employee_form(self, edit_mode=False):
        """Display the form for adding or editing an employee."""

        self.clear_content()

        if not edit_mode:
            self.selected_employee_id = None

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
            text=t("add_new_employee"),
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
            t("name")
        )

        self.name_entry = self.create_entry(
            self.fields_frame
        )

        self.name_entry.focus()

        self.create_label(
            self.fields_frame,
            t("job_title")
        )

        self.job_title_entry = self.create_entry(
            self.fields_frame
        )

        self.create_label(
            self.fields_frame,
            t("phone_number")
        )

        self.phone_entry = self.create_entry(
            self.fields_frame
        )

        self.create_label(
            self.fields_frame,
            t("address")
        )

        self.address_entry = self.create_entry(
            self.fields_frame
        )

        self.create_label(
            self.fields_frame,
            t("email")
        )

        self.email_entry = self.create_entry(
            self.fields_frame
        )

        self.create_label(
            self.fields_frame,
            t("hire_date")
        )

        self.hire_date_frame = ttk.Frame(
            self.fields_frame
        )

        self.hire_date_frame.pack(
            anchor="w",
            padx=20,
            pady=(3, 8)
        )

        self.hire_day_combobox = ttk.Combobox(
            self.hire_date_frame,
            width=8,
            state="readonly",
            values=get_days()
        )

        self.hire_day_combobox.pack(
            side="left",
            padx=(0, 5)
        )

        self.hire_month_combobox = ttk.Combobox(
            self.hire_date_frame,
            width=13,
            state="readonly",
            values=get_months()
        )

        self.hire_month_combobox.pack(
            side="left",
            padx=5
        )

        self.hire_year_combobox = ttk.Combobox(
            self.hire_date_frame,
            width=8,
            state="readonly",
            values=get_years()
        )

        self.hire_year_combobox.pack(
            side="left",
            padx=5
        )

        if not edit_mode:

            today_day, today_month, today_year = get_today_values()

            self.hire_day_combobox.set(today_day)
            self.hire_month_combobox.set(today_month)
            self.hire_year_combobox.set(today_year)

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
            command=self.save_employee
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_employees_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =====================================================
    # Edit Employee
    # =====================================================

    def show_edit_employee_form(self):
        """Display the selected employee data in the edit form."""

        if self.selected_employee_id is None:

            messagebox.showwarning(
                t("edit"),
                t("please_select_employee")
            )

            return

        employee = get_employee_by_id(
            self.selected_employee_id
        )

        if employee is None:

            self.selected_employee_id = None

            messagebox.showwarning(
                t("edit"),
                t("please_select_employee")
            )

            return

        self.show_add_employee_form(
            edit_mode=True
        )

        self.form_title.config(
            text=t("edit")
        )

        self.name_entry.insert(
            0,
            employee[1]
        )

        self.job_title_entry.insert(
            0,
            employee[2]
        )

        self.phone_entry.insert(
            0,
            employee[3] or ""
        )

        self.address_entry.insert(
            0,
            employee[4] or ""
        )

        self.email_entry.insert(
            0,
            employee[5] or ""
        )

        # -------------------------------------------------
        # Hire Date
        # -------------------------------------------------
        # الحقل كان نصًا حرًا سابقًا، لذا قد تحتوي سجلات قديمة على
        # قيم لا تطابق صيغة YYYY-MM-DD (أو تكون فارغة). في هذه الحالة
        # نترك القوائم المنسدلة بلا تحديد بدل رفع خطأ.

        hire_date = employee[6]

        if hire_date:

            try:

                year, month, day = hire_date.split("-")

                month_names = get_months()

                month_index = int(month) - 1

                if 0 <= month_index < len(month_names):

                    self.hire_day_combobox.set(str(int(day)))
                    self.hire_month_combobox.set(month_names[month_index])
                    self.hire_year_combobox.set(year)

            except (ValueError, IndexError):

                pass

    # =====================================================
    # Save Employee
    # =====================================================

    def save_employee(self):
        """Validate and save the current employee record."""

        name = self.name_entry.get().strip()
        job_title = self.job_title_entry.get().strip()
        phone_number = self.phone_entry.get().strip()
        address = self.address_entry.get().strip()
        email = self.email_entry.get().strip()

        hire_day = self.hire_day_combobox.get().strip()
        hire_month = self.hire_month_combobox.get().strip()
        hire_year = self.hire_year_combobox.get().strip()

        if name == "":

            messagebox.showwarning(
                t("warning"),
                t("please_enter_employee_name")
            )

            return

        # حقل تاريخ التعيين اختياري: يمكن تركه فارغًا بالكامل، لكن إذا
        # اختار المستخدم جزءًا منه فقط (يومًا بدون شهر مثلًا) نرفض ذلك
        # بدل حفظ تاريخ غير مكتمل بصمت.

        hire_date_parts_selected = [hire_day, hire_month, hire_year]

        if all(part == "" for part in hire_date_parts_selected):
            hire_date = ""

        elif any(part == "" for part in hire_date_parts_selected):

            messagebox.showwarning(
                t("warning"),
                t("please_select_valid_hire_date")
            )

            return

        else:

            hire_date = build_date(hire_day, hire_month, hire_year)

            if hire_date is None:

                messagebox.showwarning(
                    t("warning"),
                    t("please_select_valid_hire_date")
                )

                return

        if self.selected_employee_id is None:

            add_employee(
                name,
                job_title,
                phone_number,
                address,
                email,
                hire_date
            )

            messagebox.showinfo(
                t("success"),
                t("employee_added")
            )

        else:

            update_employee(
                self.selected_employee_id,
                name,
                job_title,
                phone_number,
                address,
                email,
                hire_date
            )

            messagebox.showinfo(
                t("success"),
                t("employee_updated")
            )

        self.selected_employee_id = None

        self.show_employees_table()

    # =====================================================
    # Select Employee
    # =====================================================

    def select_employee(self, event):
        """Store the ID of the selected employee."""

        selected = event.widget.selection()

        if selected:

            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_employee_id = values[0]

    # =====================================================
    # Delete Employee
    # =====================================================

    def delete_selected_employee(self):
        """Delete the selected employee after confirmation."""

        if self.selected_employee_id is None:
            return

        answer = messagebox.askyesno(
            t("delete_employee"),
            t("delete_employee_confirm")
        )

        if answer:

            try:
                delete_employee(
                    self.selected_employee_id
                )

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    t("delete_employee"),
                    t("employee_has_records_cannot_delete")
                )

                return

            self.selected_employee_id = None

            self.show_employees_table()

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):
        """Display the employee search page."""

        self.clear_content()

        search_name = ttk.Label(
            self.content_frame,
            text=t("search_employee"),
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
            command=self.search_employees
        )

        find_button.pack(
            anchor="w",
            padx=20
        )

        # -------------------------------------------------
        # Search Table
        # -------------------------------------------------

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
                "Job Title",
                "Phone Number",
                "Address",
                "Email",
                "Hire Date"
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
            "Job Title",
            text=t("job_title")
        )

        self.search_table.heading(
            "Phone Number",
            text=t("phone_number")
        )

        self.search_table.heading(
            "Address",
            text=t("address")
        )

        self.search_table.heading(
            "Email",
            text=t("email")
        )

        self.search_table.heading(
            "Hire Date",
            text=t("hire_date")
        )

        self.search_table.column(
            "ID",
            width=10,
            anchor="center"
        )

        self.search_table.column(
            "Name",
            width=200,
            anchor="w"
        )

        self.search_table.column(
            "Job Title",
            width=180,
            anchor="w"
        )

        self.search_table.column(
            "Phone Number",
            width=160,
            anchor="w"
        )

        self.search_table.column(
            "Address",
            width=250,
            anchor="w"
        )

        self.search_table.column(
            "Email",
            width=250,
            anchor="w"
        )

        self.search_table.column(
            "Hire Date",
            width=130,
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
            self.select_employee
        )

        # -------------------------------------------------
        # Cancel
        # -------------------------------------------------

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
            command=self.show_employees_table
        )

        cancel_button.pack(
            side="right"
        )

    # =====================================================
    # Search Employees
    # =====================================================

    def search_employees(self):
        """Search for employees by name and display the results."""

        name = self.search_entry.get().strip()

        if name == "":

            messagebox.showwarning(
                t("search"),
                t("please_enter_employee_name_search")
            )

            return

        employees = search_employees(name)

        for item in self.search_table.get_children():
            self.search_table.delete(item)

        for employee in employees:

            self.search_table.insert(
                "",
                "end",
                values=employee
            )

    # =====================================================
    # Helper Functions
    # =====================================================

    def create_label(self, parent, text):
        """Create and return a form label."""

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
