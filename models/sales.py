from contextlib import closing

from .database import get_connection
from .book import (
    get_book_id,
    check_book_quantity,
    increase_book_quantity,
    decrease_book_quantity
)
from .employees import get_employee_id
from .customers import get_customer_id


def add_sale(book_name, employee_name, customer_name, sold_price, sale_date, quantity):
    """Add a sale record and decrease the book stock quantity."""

    book_id = get_book_id(book_name)
    employee_id = get_employee_id(employee_name)
    customer_id = get_customer_id(customer_name)

    if book_id is None:
        return False

    if employee_id is None:
        return False

    if customer_id is None:
        return False

    if quantity <= 0:
        return False

    sql = """
    INSERT INTO sales
        (book_id, employee_id, customer_id, sold_price, sale_date, quantity)
    VALUES (?, ?, ?, ?, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            if not check_book_quantity(book_id, quantity, connection):
                return False

            decrease_book_quantity(book_id, quantity, connection)

            connection.execute(
                sql,
                (book_id, employee_id, customer_id, sold_price, sale_date, quantity)
            )

    return True


def get_all_sales():
    """Return all sales records."""

    sql = """
    SELECT
        sales.id,
        books.title,
        employees.name,
        customers.name,
        sales.sold_price,
        sales.sale_date,
        sales.quantity
    FROM sales
    JOIN books ON sales.book_id = books.id
    JOIN employees ON sales.employee_id = employees.id
    JOIN customers ON sales.customer_id = customers.id
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def get_sale_by_id(sale_id):
    """Return a sale record by ID."""

    sql = """
    SELECT
        sales.id,
        sales.book_id,
        sales.employee_id,
        sales.customer_id,
        sales.sold_price,
        sales.sale_date,
        sales.quantity
    FROM sales
    WHERE sales.id = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (sale_id,))
        return cursor.fetchone()


def update_sale(sale_id, book_name, employee_name, customer_name, sold_price, sale_date, quantity):
    """Update a sale record and adjust the book stock quantity."""

    old_sale = get_sale_by_id(sale_id)

    if old_sale is None:
        return False

    old_book_id = old_sale[1]
    old_quantity = old_sale[6]

    book_id = get_book_id(book_name)
    employee_id = get_employee_id(employee_name)
    customer_id = get_customer_id(customer_name)

    if book_id is None:
        return False

    if employee_id is None:
        return False

    if customer_id is None:
        return False

    if quantity <= 0:
        return False

    sql = """
    UPDATE sales SET
        book_id = ?,
        employee_id = ?,
        customer_id = ?,
        sold_price = ?,
        sale_date = ?,
        quantity = ?
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            increase_book_quantity(old_book_id, old_quantity, connection)

            if not check_book_quantity(book_id, quantity, connection):
                decrease_book_quantity(old_book_id, old_quantity, connection)
                return False

            connection.execute(
                sql,
                (book_id, employee_id, customer_id, sold_price, sale_date, quantity, sale_id)
            )

            decrease_book_quantity(book_id, quantity, connection)

            return True


def delete_sale(sale_id):
    """Delete a sale record and restore the book quantity to stock."""

    sale = get_sale_by_id(sale_id)

    if sale is None:
        return False

    book_id = sale[1]
    quantity = sale[6]

    sql = """
    DELETE
    FROM sales
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            increase_book_quantity(book_id, quantity, connection)
            connection.execute(sql, (sale_id,))

            return True


def search_sales(book_title):
    """Search sales records by book title."""

    sql = """
    SELECT
        sales.id,
        books.title,
        employees.name,
        customers.name,
        sales.sold_price,
        sales.sale_date,
        sales.quantity
    FROM sales
    JOIN books ON sales.book_id = books.id
    JOIN employees ON sales.employee_id = employees.id
    JOIN customers ON sales.customer_id = customers.id
    WHERE books.title LIKE ?
    """
    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + book_title + "%",))
        return cursor.fetchall()
