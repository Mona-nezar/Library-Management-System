from tkinter import ttk, messagebox

from models.employees import (
    add_employee,
    get_all_employees,
    update_employee,
    delete_employee,
    search_employees,
    get_employee_by_id
)

from translations import t


class EmployeesView:

    def __init__(self, parent):

        self.parent = parent
        self.selected_employee_id = None

        self.create_layout()
        self.show_employees_table()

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

        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # =====================================================
    # Employees Table
    # =====================================================

    def show_employees_table(self):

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

        self.hire_date_entry = self.create_entry(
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

        if self.selected_employee_id is None:

            messagebox.showwarning(
                t("edit"),
                t("please_select_employee")
            )

            return

        self.show_add_employee_form(
            edit_mode=True
        )

        employee = get_employee_by_id(
            self.selected_employee_id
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
            employee[3]
        )

        self.address_entry.insert(
            0,
            employee[4]
        )

        self.email_entry.insert(
            0,
            employee[5]
        )

        self.hire_date_entry.insert(
            0,
            employee[6]
        )

    # =====================================================
    # Save Employee
    # =====================================================

    def save_employee(self):

        name = self.name_entry.get().strip()
        job_title = self.job_title_entry.get().strip()
        phone_number = self.phone_entry.get().strip()
        address = self.address_entry.get().strip()
        email = self.email_entry.get().strip()
        hire_date = self.hire_date_entry.get().strip()

        if name == "":

            messagebox.showwarning(
                t("warning"),
                t("please_enter_employee_name")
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

        if self.selected_employee_id is None:
            return

        answer = messagebox.askyesno(
            t("delete_employee"),
            t("delete_employee_confirm")
        )

        if answer:

            delete_employee(
                self.selected_employee_id
            )

            self.selected_employee_id = None

            self.show_employees_table()

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):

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