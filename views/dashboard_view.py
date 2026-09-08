from tkinter import ttk, messagebox

from translations import t

from models.dashboard import (
    get_total_books,
    get_total_quantity,
    get_active_rentals_count,
    get_total_customers,
    get_low_stock_books,
    get_today_sales,
    get_today_revenue,
    get_today_purchases,
    get_damaged_quantity,
    get_active_rentals
)


class DashboardView:

    def __init__(self, parent):
        """Initialize the dashboard view and load dashboard data."""

        self.parent = parent

        self.create_layout()
        self.load_dashboard()

    # =====================================================
    # Main Layout
    # =====================================================

    def create_layout(self):
        """Create the main dashboard layout."""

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
            text=t("dashboard"),
            style="Title.TLabel"
        )

        self.title_label.pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        self.subtitle_label = ttk.Label(
            self.header_frame,
            text=t("library_overview"),
            style="Field.TLabel"
        )

        self.subtitle_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        self.separator = ttk.Frame(
            self.main_frame,
            height=1,
            style="Separator.TFrame"
        )

        self.separator.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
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

        # -------------------------------------------------
        # Top Buttons
        # -------------------------------------------------

        self.top_frame = ttk.Frame(
            self.content_frame
        )

        self.top_frame.pack(
            fill="x",
            pady=(0, 15)
        )

        self.refresh_button = ttk.Button(
            self.top_frame,
            text=t("refresh"),
            command=self.load_dashboard
        )

        self.refresh_button.pack(
            side="right"
        )

        # -------------------------------------------------
        # Statistics Cards
        # -------------------------------------------------

        self.cards_frame = ttk.Frame(
            self.content_frame
        )

        self.cards_frame.pack(
            fill="x",
            pady=(0, 20)
        )

        self.cards_frame.columnconfigure(
            0,
            weight=1
        )

        self.cards_frame.columnconfigure(
            1,
            weight=1
        )

        self.cards_frame.columnconfigure(
            2,
            weight=1
        )

        self.cards_frame.columnconfigure(
            3,
            weight=1
        )

        # Card 1

        self.total_books_card = self.create_card(
            self.cards_frame,
            t("total_books")
        )

        self.total_books_card.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 8)
        )

        # Card 2

        self.total_quantity_card = self.create_card(
            self.cards_frame,
            t("available_copies")
        )

        self.total_quantity_card.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=8
        )

        # Card 3

        self.active_rentals_card = self.create_card(
            self.cards_frame,
            t("active_rentals")
        )

        self.active_rentals_card.grid(
            row=0,
            column=2,
            sticky="nsew",
            padx=8
        )

        # Card 4

        self.customers_card = self.create_card(
            self.cards_frame,
            t("customers")
        )

        self.customers_card.grid(
            row=0,
            column=3,
            sticky="nsew",
            padx=(8, 0)
        )

        # -------------------------------------------------
        # Middle Section
        # -------------------------------------------------

        self.middle_frame = ttk.Frame(
            self.content_frame
        )

        self.middle_frame.pack(
            fill="both",
            expand=True
        )

        self.middle_frame.columnconfigure(
            0,
            weight=2
        )

        self.middle_frame.columnconfigure(
            1,
            weight=1
        )

        self.middle_frame.rowconfigure(
            0,
            weight=1
        )

        # -------------------------------------------------
        # Active Rentals
        # -------------------------------------------------

        self.rentals_frame = ttk.Frame(
            self.middle_frame
        )

        self.rentals_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 10)
        )

        self.rentals_title = ttk.Label(
            self.rentals_frame,
            text=t("active_rentals"),
            style="FormTitle.TLabel"
        )

        self.rentals_title.pack(
            anchor="w",
            pady=(0, 10)
        )

        self.rentals_table_frame = ttk.Frame(
            self.rentals_frame
        )

        self.rentals_table_frame.pack(
            fill="both",
            expand=True
        )

        self.rentals_table = ttk.Treeview(
            self.rentals_table_frame,
            columns=(
                "id",
                "book",
                "customer",
                "borrow_date",
                "due_date",
                "quantity"
            ),
            show="headings"
        )

        self.rentals_table.heading(
            "id",
            text="ID"
        )

        self.rentals_table.heading(
            "book",
            text=t("book")
        )

        self.rentals_table.heading(
            "customer",
            text=t("customers")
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
            "quantity",
            text=t("quantity")
        )

        self.rentals_table.column(
            "id",
            width=40,
            anchor="center"
        )

        self.rentals_table.column(
            "book",
            width=180,
            anchor="w"
        )

        self.rentals_table.column(
            "customer",
            width=150,
            anchor="w"
        )

        self.rentals_table.column(
            "borrow_date",
            width=100,
            anchor="center"
        )

        self.rentals_table.column(
            "due_date",
            width=100,
            anchor="center"
        )

        self.rentals_table.column(
            "quantity",
            width=70,
            anchor="center"
        )

        rentals_scrollbar = ttk.Scrollbar(
            self.rentals_table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.rentals_table.yview
        )

        self.rentals_table.configure(
            yscrollcommand=rentals_scrollbar.set
        )

        self.rentals_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        rentals_scrollbar.pack(
            side="right",
            fill="y"
        )

        # -------------------------------------------------
        # Right Section
        # -------------------------------------------------

        self.right_frame = ttk.Frame(
            self.middle_frame
        )

        self.right_frame.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        # -------------------------------------------------
        # Low Stock
        # -------------------------------------------------

        self.low_stock_title = ttk.Label(
            self.right_frame,
            text=t("low_stock_books"),
            style="FormTitle.TLabel"
        )

        self.low_stock_title.pack(
            anchor="w",
            pady=(0, 10)
        )

        self.low_stock_table_frame = ttk.Frame(
            self.right_frame
        )

        self.low_stock_table_frame.pack(
            fill="both",
            expand=True
        )

        self.low_stock_table = ttk.Treeview(
            self.low_stock_table_frame,
            columns=(
                "id",
                "book",
                "quantity"
            ),
            show="headings"
        )

        self.low_stock_table.heading(
            "id",
            text="ID"
        )

        self.low_stock_table.heading(
            "book",
            text=t("book")
        )

        self.low_stock_table.heading(
            "quantity",
            text=t("qty")
        )

        self.low_stock_table.column(
            "id",
            width=40,
            anchor="center"
        )

        self.low_stock_table.column(
            "book",
            width=180,
            anchor="w"
        )

        self.low_stock_table.column(
            "quantity",
            width=60,
            anchor="center"
        )

        low_stock_scrollbar = ttk.Scrollbar(
            self.low_stock_table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.low_stock_table.yview
        )

        self.low_stock_table.configure(
            yscrollcommand=low_stock_scrollbar.set
        )

        self.low_stock_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        low_stock_scrollbar.pack(
            side="right",
            fill="y"
        )

        # -------------------------------------------------
        # Bottom Statistics
        # -------------------------------------------------

        self.bottom_frame = ttk.Frame(
            self.content_frame
        )

        self.bottom_frame.pack(
            fill="x",
            pady=(20, 0)
        )

        self.today_sales_label = ttk.Label(
            self.bottom_frame,
            text=f"{t('today_sales')}: 0",
            style="Field.TLabel"
        )

        self.today_sales_label.pack(
            side="left",
            padx=(0, 30)
        )

        self.today_revenue_label = ttk.Label(
            self.bottom_frame,
            text=f"{t('today_revenue')}: 0",
            style="Field.TLabel"
        )

        self.today_revenue_label.pack(
            side="left",
            padx=(0, 30)
        )

        self.today_purchases_label = ttk.Label(
            self.bottom_frame,
            text=f"{t('today_purchases')}: 0",
            style="Field.TLabel"
        )

        self.today_purchases_label.pack(
            side="left",
            padx=(0, 30)
        )

        self.damaged_label = ttk.Label(
            self.bottom_frame,
            text=f"{t('damaged_copies')}: 0",
            style="Field.TLabel"
        )

        self.damaged_label.pack(
            side="left"
        )

    # =====================================================
    # Create Card
    # =====================================================

    def create_card(self, parent, title):
        """Create a statistics card and return its frame."""

        frame = ttk.Frame(
            parent,
            relief="solid",
            borderwidth=1
        )

        title_label = ttk.Label(
            frame,
            text=title,
            style="Field.TLabel"
        )

        title_label.pack(
            anchor="w",
            padx=15,
            pady=(12, 3)
        )

        value_label = ttk.Label(
            frame,
            text="0",
            style="FormTitle.TLabel"
        )

        value_label.pack(
            anchor="w",
            padx=15,
            pady=(0, 12)
        )

        frame.value_label = value_label

        return frame

    # =====================================================
    # Load Dashboard
    # =====================================================

    def load_dashboard(self):
        """Load and display the latest dashboard statistics."""

        try:

            # -------------------------------------------------
            # Cards
            # -------------------------------------------------

            total_books = get_total_books()

            total_quantity = get_total_quantity()

            active_rentals = get_active_rentals_count()

            total_customers = get_total_customers()

            self.total_books_card.value_label.config(
                text=str(total_books)
            )

            self.total_quantity_card.value_label.config(
                text=str(total_quantity)
            )

            self.active_rentals_card.value_label.config(
                text=str(active_rentals)
            )

            self.customers_card.value_label.config(
                text=str(total_customers)
            )

            # -------------------------------------------------
            # Active Rentals
            # -------------------------------------------------

            for item in self.rentals_table.get_children():
                self.rentals_table.delete(item)

            active_rentals_list = get_active_rentals()

            for rental in active_rentals_list:
                self.rentals_table.insert(
                    "",
                    "end",
                    values=rental
                )

            # -------------------------------------------------
            # Low Stock
            # -------------------------------------------------

            for item in self.low_stock_table.get_children():
                self.low_stock_table.delete(item)

            low_stock_books = get_low_stock_books()

            for book in low_stock_books:
                self.low_stock_table.insert(
                    "",
                    "end",
                    values=book
                )

            # -------------------------------------------------
            # Bottom Statistics
            # -------------------------------------------------

            today_sales = get_today_sales()

            today_revenue = get_today_revenue()

            today_purchases = get_today_purchases()

            damaged_quantity = get_damaged_quantity()

            self.today_sales_label.config(
                text=f"{t('today_sales')}: {today_sales}"
            )

            self.today_revenue_label.config(
                text=f"{t('today_revenue')}: {today_revenue:.2f}"
            )

            self.today_purchases_label.config(
                text=f"{t('today_purchases')}: {today_purchases}"
            )

            self.damaged_label.config(
                text=f"{t('damaged_copies')}: {damaged_quantity}"
            )

        except Exception as error:

            messagebox.showerror(
                t("dashboard_error"),
                f"{t('unable_to_load_dashboard')}\n\n{error}"
            )