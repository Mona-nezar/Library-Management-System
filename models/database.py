import sqlite3
import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent

import os
import sys


def get_db_path():
    if getattr(sys, "frozen", False):
        # عندما يعمل البرنامج كـ EXE
        base_dir = os.path.dirname(sys.executable)
    else:
        # عندما يعمل من Python / VS Code
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)

    return os.path.join(data_dir, "library.db")


DB_PATH = get_db_path()

connection = sqlite3.connect(DB_PATH)
print("Database Connected Successfully")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS authors 
               (id INTEGER PRIMARY KEY,
               name TEXT,
               nationality TEXT,
               about TEXT)""")
cursor.execute("""CREATE TABLE IF NOT EXISTS publishers
               (id INTEGER PRIMARY KEY,
               name TEXT,
               email TEXT,
               phone_number TEXT,
               address TEXT)""")
cursor.execute("""CREATE TABLE IF NOT EXISTS employees
               (id INTEGER PRIMARY KEY,
               name TEXT,
               job_title TEXT,
               phone_number TEXT,
               address TEXT,
               email TEXT,
               hire_date TEXT)""")
cursor.execute("""CREATE TABLE IF NOT EXISTS books
               (id INTEGER PRIMARY KEY,
                title TEXT,
                authors_id INTEGER,
               publishers_id INTEGER,
               sale_price REAL,
               about TEXT,
               quantity INTEGER DEFAULT 0,
               FOREIGN KEY(authors_id) 
               REFERENCES authors(id),
               FOREIGN KEY (publishers_id)
               REFERENCES publishers(id))""")
cursor.execute("""CREATE TABLE IF NOT EXISTS purchases
               (id INTEGER PRIMARY KEY,
               books_id INTEGER,
               publishers_id INTEGER,
               employees_id INTEGER,
               quantity INTEGER,
               purchase_date TEXT,
               purchase_price REAL,
               FOREIGN KEY (books_id)
               REFERENCES books(id),
               FOREIGN KEY (employees_id)
               REFERENCES employees(id),
               FOREIGN KEY (publishers_id)
               REFERENCES publishers(id))""")
cursor.execute("""CREATE TABLE IF NOT EXISTS customers
               (id INTEGER PRIMARY KEY,
               name TEXT,
               phone_number TEXT,
               email TEXT,
               address TEXT)""")
cursor.execute("""CREATE TABLE IF NOT EXISTS sales
               (id INTEGER PRIMARY KEY,
               books_id INTEGER,
               employees_id INTEGER,
               customers_id INTEGER,
               sold_price REAL,
               sale_date TEXT,
               quantity INTEGER,
               FOREIGN KEY (books_id)
               REFERENCES books(id),
               FOREIGN KEY(employees_id)
               REFERENCES employees(id),
               FOREIGN KEY (customers_id)
               REFERENCES customers(id))""")
cursor.execute("""CREATE TABLE IF NOT EXISTS Rentals
               (id INTEGER PRIMARY KEY,
               books_id INTEGER,
               employees_id INTEGER,
               customers_id INTEGER,
               borrow_date TEXT,
               due_date TEXT,
               return_date TEXT,
               borrow_price REAL,
               quantity INTEGER,
               FOREIGN KEY(books_id)
               REFERENCES books(id),
               FOREIGN KEY(employees_id)
               REFERENCES employees(id),
               FOREIGN KEY (customers_id)
               REFERENCES customers(id))""")
cursor.execute("""CREATE TABLE IF NOT EXISTS damaged
               (id INTEGER PRIMARY KEY,
               books_id INTEGER,
               employees_id INTEGER,
               damage_date TEXT,
               cause_damage TEXT,
               quantity INTEGER,
               FOREIGN KEY (books_id)
               REFERENCES books(id),
               FOREIGN KEY (employees_id)
               REFERENCES employees(id))""")
connection.commit()
#connection.close()