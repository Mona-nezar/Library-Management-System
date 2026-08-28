
from models.database import connection, cursor

from models.book import (
    get_books_id,
    check_book_quantity,
    increase_book_quantity,
    decrease_book_quantity
)

from models.employees import get_employee_id
from models.customers import get_customer_id


def add_rental(
    book_name,
    employee_name,
    customer_name,
    borrow_date,
    due_date,
    borrow_price,
    quantity
):

    books_id = get_books_id(book_name)
    employees_id = get_employee_id(employee_name)
    customers_id = get_customer_id(customer_name)

    if books_id is None:
        return False

    if employees_id is None:
        return False

    if customers_id is None:
        return False

    if quantity <= 0:
        return False

    if not check_book_quantity(
        books_id,
        quantity
    ):
        return False

    sql = """INSERT INTO rentals
    (books_id,
     employees_id,
     customers_id,
     borrow_date,
     due_date,
     return_date,
     borrow_price,
     quantity)
    VALUES (?, ?, ?, ?, ?, NULL, ?, ?)"""

    cursor.execute(
        sql,
        (
            books_id,
            employees_id,
            customers_id,
            borrow_date,
            due_date,
            borrow_price,
            quantity
        )
    )

    decrease_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


def get_all_rentals():

    sql = """SELECT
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
    LEFT JOIN books
        ON rentals.books_id = books.id
    LEFT JOIN employees
        ON rentals.employees_id = employees.id
    LEFT JOIN customers
        ON rentals.customers_id = customers.id
    WHERE rentals.return_date IS NOT NULL"""

    cursor.execute(sql)

    return cursor.fetchall()


def get_active_rentals():

    sql = """SELECT
    rentals.id,
    books.title,
    employees.name,
    customers.name,
    rentals.borrow_date,
    rentals.due_date,
    rentals.borrow_price,
    rentals.quantity
    FROM rentals
    LEFT JOIN books
        ON rentals.books_id = books.id
    LEFT JOIN employees
        ON rentals.employees_id = employees.id
    LEFT JOIN customers
        ON rentals.customers_id = customers.id
    WHERE rentals.return_date IS NULL"""

    cursor.execute(sql)

    return cursor.fetchall()


def get_rental_by_id(rental_id):

    sql = """SELECT
    rentals.id,
    rentals.books_id,
    rentals.employees_id,
    rentals.customers_id,
    rentals.borrow_date,
    rentals.due_date,
    rentals.return_date,
    rentals.borrow_price,
    rentals.quantity
    FROM rentals
    WHERE rentals.id = ?"""

    cursor.execute(
        sql,
        (rental_id,)
    )

    return cursor.fetchone()


def return_rental(
    rental_id,
    return_date
):

    rental = get_rental_by_id(
        rental_id
    )

    if rental is None:
        return False

    books_id = rental[1]
    old_return_date = rental[6]
    quantity = rental[8]

    # The book has already been returned.
    if old_return_date is not None:
        return False

    sql = """UPDATE rentals
    SET return_date = ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            return_date,
            rental_id
        )
    )

    increase_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


def update_rental(
    rental_id,
    book_name,
    employee_name,
    customer_name,
    borrow_date,
    due_date,
    borrow_price,
    quantity
):

    rental = get_rental_by_id(
        rental_id
    )

    if rental is None:
        return False

    old_books_id = rental[1]
    old_return_date = rental[6]
    old_quantity = rental[8]

    books_id = get_books_id(
        book_name
    )

    employees_id = get_employee_id(
        employee_name
    )

    customers_id = get_customer_id(
        customer_name
    )

    if books_id is None:
        return False

    if employees_id is None:
        return False

    if customers_id is None:
        return False

    if quantity <= 0:
        return False

    # If the rental is already returned,
    # we can edit its information without
    # changing the current book quantity.
    if old_return_date is not None:

        sql = """UPDATE rentals SET
        books_id = ?,
        employees_id = ?,
        customers_id = ?,
        borrow_date = ?,
        due_date = ?,
        borrow_price = ?,
        quantity = ?
        WHERE id = ?"""

        cursor.execute(
            sql,
            (
                books_id,
                employees_id,
                customers_id,
                borrow_date,
                due_date,
                borrow_price,
                quantity,
                rental_id
            )
        )

        connection.commit()

        return True

    # Return the old borrowed quantity first.
    increase_book_quantity(
        old_books_id,
        old_quantity
    )

    # Check whether the new quantity is available.
    if not check_book_quantity(
        books_id,
        quantity
    ):

        # Restore the old stock state.
        decrease_book_quantity(
            old_books_id,
            old_quantity
        )

        return False

    sql = """UPDATE rentals SET
    books_id = ?,
    employees_id = ?,
    customers_id = ?,
    borrow_date = ?,
    due_date = ?,
    borrow_price = ?,
    quantity = ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            books_id,
            employees_id,
            customers_id,
            borrow_date,
            due_date,
            borrow_price,
            quantity,
            rental_id
        )
    )

    decrease_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


def delete_rental(rental_id):

    rental = get_rental_by_id(
        rental_id
    )

    if rental is None:
        return False

    books_id = rental[1]
    return_date = rental[6]
    quantity = rental[8]

    sql = """DELETE FROM rentals
    WHERE id = ?"""

    cursor.execute(
        sql,
        (rental_id,)
    )

    # Only return the books to stock
    # if this rental was still active.
    if return_date is None:

        increase_book_quantity(
            books_id,
            quantity
        )

    connection.commit()

    return True


def search_rentals(book_title):

    sql = """SELECT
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
    LEFT JOIN books
        ON rentals.books_id = books.id
    LEFT JOIN employees
        ON rentals.employees_id = employees.id
    LEFT JOIN customers
        ON rentals.customers_id = customers.id
    WHERE books.title LIKE ?"""

    cursor.execute(
        sql,
        ("%" + book_title + "%",)
    )

    return cursor.fetchall()

