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


def add_rental(book_name, employee_name, customer_name, borrow_date, due_date, borrow_price, quantity):
    """Add a rental record and decrease the book stock quantity.

    Returns the new rental's ID, or False on validation/stock failure.
    """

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
    INSERT INTO rentals
        (book_id, employee_id, customer_id, borrow_date, due_date, return_date, borrow_price, quantity)
    VALUES (?, ?, ?, ?, ?, NULL, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            if not check_book_quantity(book_id, quantity, connection):
                return False

            decrease_book_quantity(book_id, quantity, connection)

            cursor = connection.execute(
                sql,
                (book_id, employee_id, customer_id, borrow_date, due_date, borrow_price, quantity)
            )

            return cursor.lastrowid


def get_all_rentals():
    """Return all completed rental records."""

    sql = """
    SELECT
        rentals.id,
        books.title,
        employees.name,
        customers.name,
        rentals.borrow_date,
        rentals.due_date,
        rentals.return_date,
        rentals.borrow_price,
        rentals.quantity
    FROM rentals
    JOIN books ON rentals.book_id = books.id
    JOIN employees ON rentals.employee_id = employees.id
    JOIN customers ON rentals.customer_id = customers.id
    WHERE rentals.return_date IS NOT NULL
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def get_active_rentals():
    """Return all active rental records."""

    sql = """
    SELECT
        rentals.id,
        books.title,
        employees.name,
        customers.name,
        rentals.borrow_date,
        rentals.due_date,
        rentals.borrow_price,
        rentals.quantity
    FROM rentals
    JOIN books ON rentals.book_id = books.id
    JOIN employees ON rentals.employee_id = employees.id
    JOIN customers ON rentals.customer_id = customers.id
    WHERE rentals.return_date IS NULL
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def get_rental_by_id(rental_id):
    """Return a rental record by ID."""

    sql = """
    SELECT
        rentals.id,
        rentals.book_id,
        rentals.employee_id,
        rentals.customer_id,
        rentals.borrow_date,
        rentals.due_date,
        rentals.return_date,
        rentals.borrow_price,
        rentals.quantity
    FROM rentals
    WHERE rentals.id = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (rental_id,))
        return cursor.fetchone()


def return_rental(rental_id, return_date):
    """Return a rental and restore the book quantity to stock."""

    rental = get_rental_by_id(rental_id)

    if rental is None:
        return False

    book_id = rental[1]
    old_return_date = rental[6]
    quantity = rental[8]

    if old_return_date is not None:
        return False

    sql = """
    UPDATE rentals
    SET return_date = ?
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            increase_book_quantity(book_id, quantity, connection)
            connection.execute(sql, (return_date, rental_id))

    return True


def update_rental(rental_id, book_name, employee_name, customer_name, borrow_date, due_date, borrow_price, quantity):
    """Update a rental record and adjust the book stock quantity if the rental is still active."""

    rental = get_rental_by_id(rental_id)

    if rental is None:
        return False

    old_book_id = rental[1]
    old_return_date = rental[6]
    old_quantity = rental[8]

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
    UPDATE rentals SET
        book_id = ?,
        employee_id = ?,
        customer_id = ?,
        borrow_date = ?,
        due_date = ?,
        borrow_price = ?,
        quantity = ?
    WHERE id = ?
    """

    if old_return_date is not None:
        # الإيجار مُغلق بالفعل: لا حاجة لمس المخزون، فقط تحديث بيانات السجل
        with closing(get_connection()) as connection:
            with connection:
                connection.execute(
                    sql,
                    (book_id, employee_id, customer_id, borrow_date, due_date, borrow_price, quantity, rental_id)
                )

        return True

    with closing(get_connection()) as connection:
        with connection:
            increase_book_quantity(old_book_id, old_quantity, connection)

            if not check_book_quantity(book_id, quantity, connection):
                decrease_book_quantity(old_book_id, old_quantity, connection)
                return False

            connection.execute(
                sql,
                (book_id, employee_id, customer_id, borrow_date, due_date, borrow_price, quantity, rental_id)
            )

            decrease_book_quantity(book_id, quantity, connection)

    return True


def delete_rental(rental_id):
    """Delete a rental record and restore the book quantity if it was still active."""

    rental = get_rental_by_id(rental_id)

    if rental is None:
        return False

    book_id = rental[1]
    return_date = rental[6]
    quantity = rental[8]

    sql = """
    DELETE
    FROM rentals
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            if return_date is None:
                increase_book_quantity(book_id, quantity, connection)

            connection.execute(sql, (rental_id,))

            return True


def search_rentals(book_title):
    """Search rental records by book title."""

    sql = """
    SELECT
        rentals.id,
        books.title,
        employees.name,
        customers.name,
        rentals.borrow_date,
        rentals.due_date,
        rentals.return_date,
        rentals.borrow_price,
        rentals.quantity
    FROM rentals
    JOIN books ON rentals.book_id = books.id
    JOIN employees ON rentals.employee_id = employees.id
    JOIN customers ON rentals.customer_id = customers.id
    WHERE books.title LIKE ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + book_title + "%",))
        return cursor.fetchall()