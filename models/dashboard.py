
from models.database import cursor
from models.date_helper import get_today_values, build_date


# =====================================================
# Get Today's Date
# =====================================================

def get_today_date():

    day, month, year = get_today_values()

    return build_date(
        day,
        month,
        year
    )


# =====================================================
# Total Books
# =====================================================

def get_total_books():

    sql = """SELECT COUNT(*)
    FROM books"""

    cursor.execute(sql)

    return cursor.fetchone()[0]


# =====================================================
# Total Available Copies
# =====================================================

def get_total_quantity():

    sql = """SELECT COALESCE(SUM(quantity), 0)
    FROM books"""

    cursor.execute(sql)

    return cursor.fetchone()[0]


# =====================================================
# Active Rentals
# =====================================================

def get_active_rentals_count():

    sql = """SELECT COUNT(*)
    FROM rentals
    WHERE return_date IS NULL"""

    cursor.execute(sql)

    return cursor.fetchone()[0]


# =====================================================
# Overdue Rentals
# =====================================================

def get_overdue_rentals_count():

    today = get_today_date()

    sql = """SELECT COUNT(*)
    FROM rentals
    WHERE return_date IS NULL
    AND due_date < ?"""

    cursor.execute(
        sql,
        (today,)
    )

    return cursor.fetchone()[0]


# =====================================================
# Total Customers
# =====================================================

def get_total_customers():

    sql = """SELECT COUNT(*)
    FROM customers"""

    cursor.execute(sql)

    return cursor.fetchone()[0]


# =====================================================
# Total Authors
# =====================================================

def get_total_authors():

    sql = """SELECT COUNT(*)
    FROM authors"""

    cursor.execute(sql)

    return cursor.fetchone()[0]


# =====================================================
# Total Employees
# =====================================================

def get_total_employees():

    sql = """SELECT COUNT(*)
    FROM employees"""

    cursor.execute(sql)

    return cursor.fetchone()[0]


# =====================================================
# Low Stock Books
# =====================================================

def get_low_stock_books():

    sql = """SELECT
    books.id,
    books.title,
    books.quantity
    FROM books
    WHERE books.quantity <= 3
    ORDER BY books.quantity ASC"""

    cursor.execute(sql)

    return cursor.fetchall()


# =====================================================
# Today's Sales Count
# =====================================================

def get_today_sales():

    today = get_today_date()

    sql = """SELECT COUNT(*)
    FROM sales
    WHERE sale_date = ?"""

    cursor.execute(
        sql,
        (today,)
    )

    return cursor.fetchone()[0]


# =====================================================
# Today's Revenue
# =====================================================

def get_today_revenue():

    today = get_today_date()

    sql = """SELECT
    COALESCE(
        SUM(sold_price * quantity),
        0
    )
    FROM sales
    WHERE sale_date = ?"""

    cursor.execute(
        sql,
        (today,)
    )

    return cursor.fetchone()[0]


# =====================================================
# Today's Purchases Count
# =====================================================

def get_today_purchases():

    today = get_today_date()

    sql = """SELECT COUNT(*)
    FROM purchases
    WHERE purchase_date = ?"""

    cursor.execute(
        sql,
        (today,)
    )

    return cursor.fetchone()[0]


# =====================================================
# Damaged Copies
# =====================================================

def get_damaged_quantity():

    sql = """SELECT
    COALESCE(
        SUM(quantity),
        0
    )
    FROM damaged"""

    cursor.execute(sql)

    return cursor.fetchone()[0]


# =====================================================
# Active Rentals List
# =====================================================

def get_active_rentals():

    sql = """SELECT
    rentals.id,
    books.title,
    customers.name,
    rentals.borrow_date,
    rentals.due_date,
    rentals.quantity
    FROM rentals
    LEFT JOIN books
        ON rentals.books_id = books.id
    LEFT JOIN customers
        ON rentals.customers_id = customers.id
    WHERE rentals.return_date IS NULL
    ORDER BY rentals.due_date ASC"""

    cursor.execute(sql)

    return cursor.fetchall()


# =====================================================
# Overdue Rentals List
# =====================================================

def get_overdue_rentals():

    today = get_today_date()

    sql = """SELECT
    rentals.id,
    books.title,
    customers.name,
    rentals.borrow_date,
    rentals.due_date,
    rentals.quantity
    FROM rentals
    LEFT JOIN books
        ON rentals.books_id = books.id
    LEFT JOIN customers
        ON rentals.customers_id = customers.id
    WHERE rentals.return_date IS NULL
    AND rentals.due_date < ?
    ORDER BY rentals.due_date ASC"""

    cursor.execute(
        sql,
        (today,)
    )

    return cursor.fetchall()

