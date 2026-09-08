from contextlib import closing

from .database import get_connection
from .book import (
    check_book_quantity,
    increase_book_quantity,
    decrease_book_quantity
)


def add_purchase(book_id, publisher_id, employee_id, quantity, purchase_date, purchase_price):
    """Add a purchase record and increase the book stock quantity.

    Returns the new purchase's ID.
    """

    sql = """
    INSERT INTO purchases
        (book_id, publisher_id, employee_id, quantity, purchase_date, purchase_price)
    VALUES (?, ?, ?, ?, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            cursor = connection.execute(
                sql,
                (book_id, publisher_id, employee_id, quantity, purchase_date, purchase_price)
            )

            increase_book_quantity(book_id, quantity, connection)

            return cursor.lastrowid


def get_all_purchases():
    """Return all purchase records."""

    sql = """
    SELECT
        purchases.id,
        books.title,
        publishers.name,
        employees.name,
        purchases.quantity,
        purchases.purchase_date,
        purchases.purchase_price
    FROM purchases
    JOIN books ON purchases.book_id = books.id
    JOIN publishers ON purchases.publisher_id = publishers.id
    JOIN employees ON purchases.employee_id = employees.id
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def get_purchase_by_id(purchase_id):
    """Return a purchase record by ID."""

    sql = """
    SELECT
        purchases.id,
        purchases.book_id,
        purchases.publisher_id,
        purchases.employee_id,
        purchases.quantity,
        purchases.purchase_date,
        purchases.purchase_price
    FROM purchases
    WHERE purchases.id = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (purchase_id,))
        return cursor.fetchone()


def update_purchase(purchase_id, book_id, publisher_id, employee_id, quantity, purchase_date, purchase_price):
    """Update a purchase record and adjust the book stock quantities.

    Returns False if the purchase does not exist, or if reverting the old
    quantity would leave the old book's stock negative (e.g. some of those
    copies were already sold or rented out since this purchase was recorded).
    """

    old_purchase = get_purchase_by_id(purchase_id)

    if old_purchase is None:
        return False

    old_book_id = old_purchase[1]
    old_quantity = old_purchase[4]

    sql = """
    UPDATE purchases SET
        book_id = ?,
        publisher_id = ?,
        employee_id = ?,
        quantity = ?,
        purchase_date = ?,
        purchase_price = ?
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            # نتأكد أن التراجع عن الكمية القديمة لن يجعل المخزون سالبًا
            if not check_book_quantity(old_book_id, old_quantity, connection):
                return False

            increase_book_quantity(book_id, quantity, connection)
            decrease_book_quantity(old_book_id, old_quantity, connection)

            connection.execute(
                sql,
                (book_id, publisher_id, employee_id, quantity, purchase_date, purchase_price, purchase_id)
            )

            return True


def delete_purchase(purchase_id):
    """Delete a purchase record and decrease the book stock quantity.

    Returns False if the purchase does not exist, or if the book's current
    stock is not enough to reverse this purchase (e.g. some of those copies
    were already sold or rented out).
    """

    purchase = get_purchase_by_id(purchase_id)

    if purchase is None:
        return False

    book_id = purchase[1]
    quantity = purchase[4]

    sql = """
    DELETE
    FROM purchases
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            if not check_book_quantity(book_id, quantity, connection):
                return False

            decrease_book_quantity(book_id, quantity, connection)
            connection.execute(sql, (purchase_id,))

            return True


def search_purchases(book_title):
    """Search purchase records by book title."""

    sql = """
    SELECT
        purchases.id,
        books.title,
        publishers.name,
        employees.name,
        purchases.quantity,
        purchases.purchase_date,
        purchases.purchase_price
    FROM purchases
    JOIN books ON purchases.book_id = books.id
    JOIN publishers ON purchases.publisher_id = publishers.id
    JOIN employees ON purchases.employee_id = employees.id
    WHERE books.title LIKE ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + book_title + "%",))
        return cursor.fetchall()
