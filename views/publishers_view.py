import sqlite3
from tkinter import ttk, messagebox

from models.publishers import (
    add_publisher,
    update_publisher,
    get_all_publishers,
    delete_publisher,
    search_publishers,
    get_publisher_by_id
)

from translations import t


class PublishersView:

    def __init__(self, parent):
        """Initialize the publishers view and display the publishers table."""

        self.parent = parent
        self.selected_publisher_id = None

        self.create_layout()
        self.show_publishers_table()

    # =====================================================
    # Layout
    # =====================================================

    def create_layout(self):
        """Create the main layout of the publishers view."""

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
            text=t("publishers"),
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
            text=t("add_publisher"),
            command=self.show_add_publisher_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_publisher_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_publisher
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
    # Content-changing functions
    # =====================================================

    def clear_content(self):
        """Remove all widgets from the content area."""

        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_publishers_table(self):
        """Display all publishers in the publishers table."""

        # نعيد تصفير التحديد هنا دائمًا (نفس إصلاح الملفات السابقة)
        self.selected_publisher_id = None

        self.clear_content()

        publishers = get_all_publishers()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.publishers_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "name",
                "email",
                "phone_number",
                "address"
            ),
            show="headings"
        )

        self.publishers_table.heading(
            "id",
            text="ID"
        )

        self.publishers_table.heading(
            "name",
            text=t("name")
        )

        self.publishers_table.heading(
            "email",
            text=t("email")
        )

        self.publishers_table.heading(
            "phone_number",
            text=t("phone_number")
        )

        self.publishers_table.heading(
            "address",
            text=t("address")
        )

        self.publishers_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.publishers_table.column(
            "name",
            width=250,
            anchor="w"
        )

        self.publishers_table.column(
            "email",
            width=250,
            anchor="w"
        )

        self.publishers_table.column(
            "phone_number",
            width=180,
            anchor="w"
        )

        self.publishers_table.column(
            "address",
            width=300,
            anchor="w"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.publishers_table.yview
        )

        self.publishers_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.publishers_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for publisher in publishers:
            self.publishers_table.insert(
                "",
                "end",
                values=publisher
            )

        self.publishers_table.bind(
            "<<TreeviewSelect>>",
            self.select_publisher
        )

    # =====================================================
    # Add Publisher
    # =====================================================

    def show_add_publisher_form(self, edit_mode=False):
        """Display the form for adding or editing a publisher."""

        self.clear_content()

        if not edit_mode:
            self.selected_publisher_id = None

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
            text=t("add_new_publisher"),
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
            t("email")
        )

        self.email_entry = self.create_entry(
            self.fields_frame
        )

        self.create_label(
            self.fields_frame,
            t("phone_number")
        )

        self.phone_number_entry = self.create_entry(
            self.fields_frame
        )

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
            pady=(10, 5)
        )

        self.save_button = ttk.Button(
            self.buttons_frame,
            text=t("save"),
            width=12,
            command=self.save_publisher
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_publishers_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =====================================================
    # Edit Publisher
    # =====================================================

    def show_edit_publisher_form(self):
        """Display the selected publisher data in the edit form."""

        if self.selected_publisher_id is None:

            messagebox.showwarning(
                t("edit_publisher"),
                t("please_select_publisher")
            )

            return

        publisher = get_publisher_by_id(
            self.selected_publisher_id
        )

        if publisher is None:

            self.selected_publisher_id = None

            messagebox.showwarning(
                t("edit_publisher"),
                t("please_select_publisher")
            )

            return

        self.show_add_publisher_form(
            edit_mode=True
        )

        self.form_title.config(
            text=t("edit_publisher")
        )

        self.name_entry.insert(
            0,
            publisher[1]
        )

        self.email_entry.insert(
            0,
            publisher[2] or ""
        )

        self.phone_number_entry.insert(
            0,
            publisher[3] or ""
        )

        self.address_entry.insert(
            0,
            publisher[4] or ""
        )

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):
        """Display the publisher search page."""

        self.clear_content()

        search_name = ttk.Label(
            self.content_frame,
            text=t("search_publisher_title"),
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
            command=self.search_publishers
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
                "Email",
                "Phone Number",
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
            "Email",
            text=t("email")
        )

        self.search_table.heading(
            "Phone Number",
            text=t("phone_number")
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
            "Email",
            width=250,
            anchor="w"
        )

        self.search_table.column(
            "Phone Number",
            width=180,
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
            self.select_publisher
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
            command=self.show_publishers_table
        )

        cancel_button.pack(
            side="right"
        )

    # =====================================================
    # Save Publisher
    # =====================================================

    def save_publisher(self):
        """Validate and save the current publisher record."""

        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone_number = self.phone_number_entry.get().strip()
        address = self.address_entry.get().strip()

        if name == "":

            messagebox.showwarning(
                t("warning"),
                t("please_enter_publisher_name")
            )

            return

        if self.selected_publisher_id is None:

            add_publisher(
                name,
                email,
                phone_number,
                address
            )

            messagebox.showinfo(
                t("success"),
                t("publisher_added_successfully")
            )

        else:

            update_publisher(
                self.selected_publisher_id,
                name,
                email,
                phone_number,
                address
            )

            messagebox.showinfo(
                t("success"),
                t("publisher_updated_successfully")
            )

        self.selected_publisher_id = None

        self.show_publishers_table()

    # =====================================================
    # Selection
    # =====================================================

    def select_publisher(self, event):
        """Store the ID of the selected publisher."""

        # نستخدم event.widget بدل الإشارة الثابتة لجدول واحد، لأن هذه
        # الدالة مربوطة بكل من الجدول الرئيسي وجدول نتائج البحث - وأحد
        # هذين الجدولين قد يكون "مُدمَّرًا" (destroyed) في أي لحظة معينة
        # بعد تبديل الصفحات عبر clear_content().
        selected = event.widget.selection()

        if selected:

            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_publisher_id = values[0]

    # =====================================================
    # Delete Publisher
    # =====================================================

    def delete_selected_publisher(self):
        """Delete the selected publisher after confirmation."""

        if self.selected_publisher_id is None:
            return

        answer = messagebox.askyesno(
            t("delete_publisher"),
            t("delete_publisher_confirmation")
        )

        if answer:

            try:
                delete_publisher(
                    self.selected_publisher_id
                )

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    t("delete_publisher"),
                    t("publisher_has_records_cannot_delete")
                )

                return

            self.selected_publisher_id = None

            self.show_publishers_table()

    # =====================================================
    # Search Publishers
    # =====================================================

    def search_publishers(self):
        """Search for publishers by name and display the results."""

        name = self.search_entry.get().strip()

        if name == "":

            messagebox.showwarning(
                t("search"),
                t("please_enter_publisher_search")
            )

            return

        publishers = search_publishers(name)

        for item in self.search_table.get_children():
            self.search_table.delete(item)

        for publisher in publishers:

            self.search_table.insert(
                "",
                "end",
                values=publisher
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
            pady=(0, 10),
            padx=20
        )

        return entry
