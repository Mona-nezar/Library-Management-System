from tkinter import Canvas, Tk, ttk

from views.authors_view import AuthorsView
from views.books_view import BooksView
from views.customers_view import CustomersView
from views.damaged_view import DamagedView
from views.dashboard_view import DashboardView
from views.employees_view import EmployeesView
from views.publishers_view import PublishersView
from views.purchases_view import PurchasesView
from views.rentals_view import RentalsView
from views.sales_view import SalesView
from views.settings_view import SettingsView

from styles import setup_styles, COLORS
from translations import t


root = Tk()

setup_styles(root)

root.title("Library Management System")
root.geometry("1200x700")


# =========================
# Main Layout
# =========================

sidebar = ttk.Frame(root, style="Sidebar.TFrame")

sidebar.pack(
    side="left",
    fill="y"
)

content_container = ttk.Frame(root)

content_container.pack(
    side="right",
    fill="both",
    expand=True
)

content_canvas = Canvas(
    content_container,
    highlightthickness=0,
    bg=COLORS["background"]
)

vertical_scrollbar = ttk.Scrollbar(
    content_container,
    orient="vertical",
    command=content_canvas.yview
)

horizontal_scrollbar = ttk.Scrollbar(
    content_container,
    orient="horizontal",
    command=content_canvas.xview
)

content_canvas.configure(
    yscrollcommand=vertical_scrollbar.set,
    xscrollcommand=horizontal_scrollbar.set
)

content_canvas.grid(
    row=0,
    column=0,
    sticky="nsew"
)

content_container.rowconfigure(
    0,
    weight=1
)

content_container.columnconfigure(
    0,
    weight=1
)

content_frame = ttk.Frame(
    content_canvas
)

content_window = content_canvas.create_window(
    (0, 0),
    window=content_frame,
    anchor="nw"
)


# =========================
# Scroll Management
# =========================

def update_scroll_region(event=None):
    """Update the scroll region and scrollbar visibility."""

    content_canvas.configure(
        scrollregion=content_canvas.bbox("all")
    )

    content_width = content_frame.winfo_reqwidth()
    content_height = content_frame.winfo_reqheight()

    canvas_width = content_canvas.winfo_width()
    canvas_height = content_canvas.winfo_height()

    vertical_needed = content_height > canvas_height
    horizontal_needed = content_width > canvas_width

    if vertical_needed:
        vertical_scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )
    else:
        vertical_scrollbar.grid_forget()

    if horizontal_needed:
        horizontal_scrollbar.grid(
            row=1,
            column=0,
            sticky="ew"
        )
    else:
        horizontal_scrollbar.grid_forget()

    content_canvas.configure(
        scrollregion=content_canvas.bbox("all")
    )


def update_content_size(event):
    """Adjust the content frame width AND height to the available canvas size.

    If the canvas is larger than the content's natural size in a given
    dimension, we stretch the content to fill it (so widgets inside that
    use fill/expand, like tables, actually have room to expand into).
    Otherwise we keep the content's natural size so scrolling still works
    correctly for content taller/wider than the visible area.
    """

    content_width = content_frame.winfo_reqwidth()
    content_height = content_frame.winfo_reqheight()

    new_width = event.width if content_width < event.width else content_width
    new_height = event.height if content_height < event.height else content_height

    content_canvas.itemconfigure(
        content_window,
        width=new_width,
        height=new_height
    )

    update_scroll_region()


def on_mouse_wheel(event):
    """Scroll the content area vertically using the mouse wheel."""

    content_canvas.yview_scroll(
        int(-event.delta / 120),
        "units"
    )


content_frame.bind(
    "<Configure>",
    update_scroll_region
)

content_canvas.bind(
    "<Configure>",
    update_content_size
)

content_canvas.bind(
    "<Enter>",
    lambda event: content_canvas.bind_all(
        "<MouseWheel>",
        on_mouse_wheel
    )
)

content_canvas.bind(
    "<Leave>",
    lambda event: content_canvas.unbind_all(
        "<MouseWheel>"
    )
)


# =========================
# Content Functions
# =========================

def clean_content():
    """Remove all widgets from the content area."""

    for widget in content_frame.winfo_children():
        widget.destroy()


def show_view(view_class):
    """Display the selected view in the content area."""

    clean_content()

    view_class(content_frame)


def show_settings():
    """Display the settings view and handle language changes."""

    clean_content()

    SettingsView(
        content_frame,
        on_language_saved=refresh_interface
    )


# =========================
# Refresh Interface
# =========================

def refresh_interface():
    """Refresh the interface after a language change."""

    build_sidebar()

    show_settings()


# =========================
# Build Sidebar
# =========================

def build_sidebar():
    """Build the sidebar navigation buttons."""

    for widget in sidebar.winfo_children():
        widget.destroy()

    # =========================
    # Dashboard
    # =========================

    dashboard_button = ttk.Button(
        sidebar,
        text=t("dashboard"),
        command=lambda: show_view(DashboardView)
    )

    dashboard_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    spacer1 = ttk.Frame(sidebar, style="Sidebar.TFrame")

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
        command=lambda: show_view(SalesView)
    )

    sales_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    rentals_button = ttk.Button(
        sidebar,
        text=t("rentals"),
        command=lambda: show_view(RentalsView)
    )

    rentals_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    purchases_button = ttk.Button(
        sidebar,
        text=t("purchases"),
        command=lambda: show_view(PurchasesView)
    )

    purchases_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    damaged_button = ttk.Button(
        sidebar,
        text=t("damaged"),
        command=lambda: show_view(DamagedView)
    )

    damaged_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    spacer2 = ttk.Frame(sidebar, style="Sidebar.TFrame")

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
        command=lambda: show_view(BooksView)
    )

    books_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    customers_button = ttk.Button(
        sidebar,
        text=t("customers"),
        command=lambda: show_view(CustomersView)
    )

    customers_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    authors_button = ttk.Button(
        sidebar,
        text=t("authors"),
        command=lambda: show_view(AuthorsView)
    )

    authors_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    publishers_button = ttk.Button(
        sidebar,
        text=t("publishers"),
        command=lambda: show_view(PublishersView)
    )

    publishers_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    spacer3 = ttk.Frame(sidebar, style="Sidebar.TFrame")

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
        command=lambda: show_view(EmployeesView)
    )

    employees_button.pack(
        fill="x",
        padx=10,
        pady=5
    )

    spacer4 = ttk.Frame(sidebar, style="Sidebar.TFrame")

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

show_view(DashboardView)

root.mainloop()
