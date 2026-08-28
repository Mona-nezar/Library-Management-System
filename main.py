
from tkinter import Tk, ttk

from views.books_view import BooksView
from views.dashboard_view import DashboardView
from views.authors_view import AuthorsView
from views.publishers_view import PublishersView
from views.customers_view import CustomersView
from views.employees_view import EmployeesView
from views.purchases_view import PurchasesView
from views.sales_view import SalesView
from views.rentals_view import RentalsView
from views.damaged_view import DamagedView
from views.settings_view import SettingsView

from styles import setup_styles
from translations import t

root = Tk()

setup_styles(root)

root.title("Library Management System")
root.geometry("1200x700")


# =========================
# Main Layout
# =========================

sidebar = ttk.Frame(root)

sidebar.pack(
    side="left",
    fill="y"
)

content_frame = ttk.Frame(root)

content_frame.pack(
    side="right",
    fill="both",
    expand=True
)


# =========================
# Content Functions
# =========================

def clean_content():

    for widget in content_frame.winfo_children():
        widget.destroy()


def show_dashboard():

    clean_content()
    DashboardView(content_frame)


def show_books():

    clean_content()
    BooksView(content_frame)


def show_authors():

    clean_content()
    AuthorsView(content_frame)


def show_publishers():

    clean_content()
    PublishersView(content_frame)


def show_customers():

    clean_content()
    CustomersView(content_frame)


def show_employees():

    clean_content()
    EmployeesView(content_frame)


def show_purchases():

    clean_content()
    PurchasesView(content_frame)


def show_sales():

    clean_content()
    SalesView(content_frame)


def show_rentals():

    clean_content()
    RentalsView(content_frame)


def show_damaged():

    clean_content()
    DamagedView(content_frame)


def show_settings():

    clean_content()

    SettingsView(
        content_frame,
        on_language_saved=refresh_interface
    )


# =========================
# Refresh Interface
# =========================

def refresh_interface():

    build_sidebar()

    show_settings()


# =========================
# Build Sidebar
# =========================

def build_sidebar():

    # Remove old sidebar widgets

    for widget in sidebar.winfo_children():
        widget.destroy()

    # =========================
    # Dashboard
    # =========================

    dashboard_button = ttk.Button(
        sidebar,
        text=t("dashboard"),
        command=show_dashboard
    )

    dashboard_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    # مساحة مرنة

    spacer1 = ttk.Frame(sidebar)

    spacer1.pack(
        fill="both",
        expand=True
    )

    # =========================
    # Transactions
    # =========================

    sales_button = ttk.Button(
        sidebar,
        text=t("sales"),
        command=show_sales
    )

    sales_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    rentals_button = ttk.Button(
        sidebar,
        text=t("rentals"),
        command=show_rentals
    )

    rentals_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    purchases_button = ttk.Button(
        sidebar,
        text=t("purchases"),
        command=show_purchases
    )

    purchases_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    damaged_button = ttk.Button(
        sidebar,
        text=t("damaged"),
        command=show_damaged
    )

    damaged_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    # مساحة مرنة

    spacer2 = ttk.Frame(sidebar)

    spacer2.pack(
        fill="both",
        expand=True
    )

    # =========================
    # Library
    # =========================

    books_button = ttk.Button(
        sidebar,
        text=t("books"),
        command=show_books
    )

    books_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    customers_button = ttk.Button(
        sidebar,
        text=t("customers"),
        command=show_customers
    )

    customers_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    authors_button = ttk.Button(
        sidebar,
        text=t("authors"),
        command=show_authors
    )

    authors_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    publishers_button = ttk.Button(
        sidebar,
        text=t("publishers"),
        command=show_publishers
    )

    publishers_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    # مساحة مرنة

    spacer3 = ttk.Frame(sidebar)

    spacer3.pack(
        fill="both",
        expand=True
    )

    # =========================
    # Management
    # =========================

    employees_button = ttk.Button(
        sidebar,
        text=t("employees"),
        command=show_employees
    )

    employees_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    # مساحة مرنة

    spacer4 = ttk.Frame(sidebar)

    spacer4.pack(
        fill="both",
        expand=True
    )

    # =========================
    # Settings
    # =========================

    settings_button = ttk.Button(
        sidebar,
        text=t("settings"),
        command=show_settings
    )

    settings_button.pack(
        fill="x",
        padx=10,
        pady=5
    )


# =========================
# Build Initial Interface
# =========================

build_sidebar()

show_dashboard()

root.mainloop()

