from contextlib import closing

from .database import get_connection
from .date_helper import get_today_values, build_date


def get_today_date():
    """Return today's date."""

    day, month, year = get_today_values()
    return build_date(day, month, year)


def get_total_books():
    """Return the total number of books."""

    sql = """
    SELECT COUNT(*)
    FROM books
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchone()[0]


def get_total_quantity():
    """Return the total number of available book copies."""

    sql = """
    SELECT COALESCE(SUM(quantity), 0)
    FROM books
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchone()[0]


def get_active_rentals_count():
    """Return the number of currently active rentals."""

    sql = """
    SELECT COUNT(*)
    FROM rentals
    WHERE return_date IS NULL
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchone()[0]


def get_overdue_rentals_count():
    """Return the number of overdue active rentals."""

    today = get_today_date()

    sql = """
    SELECT COUNT(*)
    FROM rentals
    WHERE return_date IS NULL
    AND due_date < ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (today,))
        return cursor.fetchone()[0]


def get_total_customers():
    """Return the total number of customers."""

    sql = """
    SELECT COUNT(*)
    FROM customers
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchone()[0]


def get_total_authors():
    """Return the total number of authors."""

    sql = """
    SELECT COUNT(*)
    FROM authors
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchone()[0]


def get_total_employees():
    """Return the total number of employees."""

    sql = """
    SELECT COUNT(*)
    FROM employees
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchone()[0]


def get_low_stock_books():
    """Return books with low stock quantities."""

    sql = """
    SELECT
        books.id,
        books.title,
        books.quantity
    FROM books
    WHERE books.quantity <= 3
    ORDER BY books.quantity ASC
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def get_today_sales():
    """Return the number of sales made today."""

    today = get_today_date()

    sql = """
    SELECT COUNT(*)
    FROM sales
    WHERE sale_date = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (today,))
        return cursor.fetchone()[0]


def get_today_revenue():
    """Return the total sales revenue for today."""

    today = get_today_date()

    sql = """
    SELECT COALESCE(SUM(sold_price * quantity), 0)
    FROM sales
    WHERE sale_date = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (today,))
        return cursor.fetchone()[0]


def get_today_purchases():
    """Return the number of purchases made today."""

    today = get_today_date()

    sql = """
    SELECT COUNT(*)
    FROM purchases
    WHERE purchase_date = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (today,))
        return cursor.fetchone()[0]


def get_damaged_quantity():
    """Return the total number of damaged book copies."""

    sql = """
    SELECT COALESCE(SUM(quantity), 0)
    FROM damaged
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchone()[0]


def get_active_rentals():
    """Return all currently active rental records."""

    sql = """
    SELECT
        rentals.id,
        books.title,
        customers.name,
        rentals.borrow_date,
        rentals.due_date,
        rentals.quantity
    FROM rentals
    JOIN books ON rentals.book_id = books.id
    JOIN customers ON rentals.customer_id = customers.id
    WHERE rentals.return_date IS NULL
    ORDER BY rentals.due_date ASC
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def get_overdue_rentals():
    """Return all overdue rental records that have not been returned."""

    today = get_today_date()

    sql = """
    SELECT
        rentals.id,
        books.title,
        customers.name,
        rentals.borrow_date,
        rentals.due_date,
        rentals.quantity
    FROM rentals
    JOIN books ON rentals.book_id = books.id
    JOIN customers ON rentals.customer_id = customers.id
    WHERE rentals.return_date IS NULL
    AND rentals.due_date < ?
    ORDER BY rentals.due_date ASC
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (today,))
        return cursor.fetchall()
