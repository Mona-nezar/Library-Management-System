from models.database import connection, cursor

from models.book import (
    increase_book_quantity,
    decrease_book_quantity
)


def add_purchase(
    books_id,
    publishers_id,
    employees_id,
    quantity,
    purchase_date,
    purchase_price
):

    sql = """INSERT INTO purchases
    (books_id, publishers_id, employees_id, quantity,
     purchase_date, purchase_price)
    VALUES (?, ?, ?, ?, ?, ?)"""

    cursor.execute(
        sql,
        (
            books_id,
            publishers_id,
            employees_id,
            quantity,
            purchase_date,
            purchase_price
        )
    )

    increase_book_quantity(
        books_id,
        quantity
    )

    connection.commit()


def get_all_purchases():

    sql = """SELECT
    purchases.id,
    books.title,
    publishers.name,
    employees.name,
    purchases.quantity,
    purchases.purchase_date,
    purchases.purchase_price
    FROM purchases
    LEFT JOIN books
        ON purchases.books_id = books.id
    LEFT JOIN publishers
        ON purchases.publishers_id = publishers.id
    LEFT JOIN employees
        ON purchases.employees_id = employees.id"""

    cursor.execute(sql)

    return cursor.fetchall()


def get_purchase_by_id(purchase_id):

    sql = """SELECT
    purchases.id,
    purchases.books_id,
    purchases.publishers_id,
    purchases.employees_id,
    purchases.quantity,
    purchases.purchase_date,
    purchases.purchase_price
    FROM purchases
    WHERE purchases.id = ?"""

    cursor.execute(
        sql,
        (purchase_id,)
    )

    return cursor.fetchone()


def update_purchase(
    purchase_id,
    books_id,
    publishers_id,
    employees_id,
    quantity,
    purchase_date,
    purchase_price
):

    old_purchase = get_purchase_by_id(
        purchase_id
    )

    old_books_id = old_purchase[1]
    old_quantity = old_purchase[4]

    sql = """UPDATE purchases SET
    books_id = ?,
    publishers_id = ?,
    employees_id = ?,
    quantity = ?,
    purchase_date = ?,
    purchase_price = ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            books_id,
            publishers_id,
            employees_id,
            quantity,
            purchase_date,
            purchase_price,
            purchase_id
        )
    )

    decrease_book_quantity(
        old_books_id,
        old_quantity
    )

    increase_book_quantity(
        books_id,
        quantity
    )

    connection.commit()


def delete_purchase(purchase_id):

    purchase = get_purchase_by_id(
        purchase_id
    )

    books_id = purchase[1]
    quantity = purchase[4]

    sql = """DELETE FROM purchases
    WHERE id = ?"""

    cursor.execute(
        sql,
        (purchase_id,)
    )

    decrease_book_quantity(
        books_id,
        quantity
    )

    connection.commit()


def search_purchases(book_title):

    sql = """SELECT
    purchases.id,
    books.title,
    publishers.name,
    employees.name,
    purchases.quantity,
    purchases.purchase_date,
    purchases.purchase_price
    FROM purchases
    LEFT JOIN books
        ON purchases.books_id = books.id
    LEFT JOIN publishers
        ON purchases.publishers_id = publishers.id
    LEFT JOIN employees
        ON purchases.employees_id = employees.id
    WHERE books.title LIKE ?"""

    cursor.execute(
        sql,
        ("%" + book_title + "%",)
    )

    return cursor.fetchall()