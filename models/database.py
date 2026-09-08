import sqlite3
import os
from pathlib import Path

APP_NAME = "library"


def get_data_directory():
    """Return the application's data directory, creating it if needed."""

    if os.name == "nt":
        base_dir = Path(os.environ.get("LOCALAPPDATA", Path.home()))
    else:
        base_dir = Path.home() / ".local" / "share"

    data_dir = base_dir / APP_NAME
    data_dir.mkdir(parents=True, exist_ok=True)

    return data_dir


DATABASE_PATH = get_data_directory() / "library.db"


def get_connection():
    """Create and return a new connection to the SQLite database.

    Callers are responsible for closing the connection they receive,
    ideally via `with contextlib.closing(get_connection()) as connection:`
    or a try/finally block.
    """

    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """Create all database tables if they do not already exist."""

    connection = get_connection()
    try:
        with connection:
            # Authors table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS authors
                   (id INTEGER PRIMARY KEY,
                   name TEXT NOT NULL,
                   nationality TEXT,
                   about TEXT)""")

            # Publishers table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS publishers
                   (id INTEGER PRIMARY KEY,
                   name TEXT NOT NULL,
                   email TEXT,
                   phone_number TEXT,
                   address TEXT)""")

            # Employees table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS employees
                   (id INTEGER PRIMARY KEY,
                   name TEXT NOT NULL,
                   job_title TEXT NOT NULL,
                   phone_number TEXT,
                   address TEXT,
                   email TEXT,
                   hire_date TEXT)""")

            # Customers table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS customers
                   (id INTEGER PRIMARY KEY,
                   name TEXT NOT NULL,
                   phone_number TEXT,
                   email TEXT,
                   address TEXT)""")

            # Books table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS books
                   (id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    author_id INTEGER NOT NULL,
                   publisher_id INTEGER NOT NULL,
                   sale_price REAL NOT NULL
                        CHECK(sale_price >= 0),
                   about TEXT,
                   quantity INTEGER NOT NULL DEFAULT 0
                        CHECK(quantity >= 0),

                   FOREIGN KEY(author_id)
                   REFERENCES authors(id)
                   ON DELETE RESTRICT,

                   FOREIGN KEY (publisher_id)
                   REFERENCES publishers(id)
                   ON DELETE RESTRICT)""")

            # فهرس فريد على عنوان الكتاب: يمنع تكرار نفس العنوان لكتابين
            # مختلفين. استُخدم فهرس UNIQUE بدل تعديل تعريف العمود مباشرة
            # لأن هذا يعمل أيضًا على قاعدة بيانات منشأة مسبقًا (بما أن
            # CREATE TABLE IF NOT EXISTS لن يُعيد تنفيذها إذا كان الجدول
            # موجودًا بالفعل، لكن هذا السطر سيُنفَّذ في كل مرة).
            connection.execute("""
                CREATE UNIQUE INDEX IF NOT EXISTS idx_books_title
                ON books(title)
            """)

            # Purchases table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS purchases
                   (id INTEGER PRIMARY KEY,
                   book_id INTEGER NOT NULL,
                   publisher_id INTEGER NOT NULL,
                   employee_id INTEGER NOT NULL,
                   quantity INTEGER NOT NULL
                        CHECK(quantity > 0),
                   purchase_date TEXT NOT NULL,
                   purchase_price REAL NOT NULL
                        CHECK(purchase_price >= 0),

                   FOREIGN KEY (book_id)
                   REFERENCES books(id)
                   ON DELETE RESTRICT,

                   FOREIGN KEY (employee_id)
                   REFERENCES employees(id)
                   ON DELETE RESTRICT,

                   FOREIGN KEY (publisher_id)
                   REFERENCES publishers(id)
                   ON DELETE RESTRICT)""")

            # Sales table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS sales
                   (id INTEGER PRIMARY KEY,
                   book_id INTEGER NOT NULL,
                   employee_id INTEGER NOT NULL,
                   customer_id INTEGER,
                   sold_price REAL NOT NULL
                        CHECK(sold_price >= 0),
                   sale_date TEXT NOT NULL,
                   quantity INTEGER NOT NULL
                        CHECK(quantity > 0),

                   FOREIGN KEY (book_id)
                   REFERENCES books(id)
                   ON DELETE RESTRICT,

                   FOREIGN KEY(employee_id)
                   REFERENCES employees(id)
                   ON DELETE RESTRICT,

                   FOREIGN KEY (customer_id)
                   REFERENCES customers(id)
                   ON DELETE RESTRICT)""")

            # Rentals table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS rentals
                   (id INTEGER PRIMARY KEY,
                   book_id INTEGER NOT NULL,
                   employee_id INTEGER NOT NULL,
                   customer_id INTEGER NOT NULL,
                   borrow_date TEXT NOT NULL,
                   due_date TEXT NOT NULL,
                   return_date TEXT,
                   borrow_price REAL NOT NULL
                        CHECK(borrow_price >= 0),
                   quantity INTEGER NOT NULL
                        CHECK(quantity > 0),

                   FOREIGN KEY(book_id)
                   REFERENCES books(id)
                   ON DELETE RESTRICT,

                   FOREIGN KEY(employee_id)
                   REFERENCES employees(id)
                   ON DELETE RESTRICT,

                   FOREIGN KEY (customer_id)
                   REFERENCES customers(id)
                   ON DELETE RESTRICT)""")

            # Damaged table
            connection.execute("""
                CREATE TABLE IF NOT EXISTS damaged
                   (id INTEGER PRIMARY KEY,
                   book_id INTEGER NOT NULL,
                   employee_id INTEGER NOT NULL,
                   damage_date TEXT NOT NULL,
                   cause_damage TEXT,
                   quantity INTEGER NOT NULL
                        CHECK(quantity > 0),

                   FOREIGN KEY (book_id)
                   REFERENCES books(id)
                   ON DELETE RESTRICT,

                   FOREIGN KEY (employee_id)
                   REFERENCES employees(id)
                   ON DELETE RESTRICT)""")

            # Users table (لتسجيل الدخول إلى الـ API عبر JWT - منفصل
            # عمدًا عن جدول employees، لأن بيانات الموظفين التجارية
            # (الاسم، تاريخ التوظيف...) لا علاقة لها بمصادقة الدخول،
            # وخلطهما معًا يُصعّب لاحقًا فصل الصلاحيات عن البيانات).
            connection.execute("""
                CREATE TABLE IF NOT EXISTS users
                   (id INTEGER PRIMARY KEY,
                   username TEXT NOT NULL UNIQUE,
                   hashed_password TEXT NOT NULL)""")
    finally:
        connection.close()


if __name__ == "__main__":
    # يسمح باختبار الملف مباشرة: python database.py
    initialize_database()
    print(f"Database initialized at: {DATABASE_PATH}")
