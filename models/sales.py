from models.database import connection, cursor

from models.book import (
    get_books_id,
    check_book_quantity,
    increase_book_quantity,
    decrease_book_quantity
)

from models.employees import get_employee_id
from models.customers import get_customer_id


def add_sale(
    book_name,
    employee_name,
    customer_name,
    sold_price,
    sale_date,
    quantity
):

    books_id = get_books_id(book_name)
    employees_id = get_employee_id(employee_name)
    customers_id = get_customer_id(customer_name)

    if books_id is None:
        return False

    if not check_book_quantity(
        books_id,
        quantity
    ):
        return False

    sql = """INSERT INTO sales
    (books_id, employees_id, customers_id,
     sold_price, sale_date, quantity)
    VALUES (?, ?, ?, ?, ?, ?)"""

    cursor.execute(
        sql,
        (
            books_id,
            employees_id,
            customers_id,
            sold_price,
            sale_date,
            quantity
        )
    )

    decrease_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


def get_all_sales():

    sql = """SELECT
    sales.id,
    books.title,
    employees.name,
    customers.name,
    sales.sold_price,
    sales.sale_date,
    sales.quantity
    FROM sales
    LEFT JOIN books
        ON sales.books_id = books.id
    LEFT JOIN employees
        ON sales.employees_id = employees.id
    LEFT JOIN customers
        ON sales.customers_id = customers.id"""

    cursor.execute(sql)

    return cursor.fetchall()


def get_sale_by_id(sale_id):

    sql = """SELECT
    sales.id,
    sales.books_id,
    sales.employees_id,
    sales.customers_id,
    sales.sold_price,
    sales.sale_date,
    sales.quantity
    FROM sales
    WHERE sales.id = ?"""

    cursor.execute(
        sql,
        (sale_id,)
    )

    return cursor.fetchone()


def update_sale(
    sale_id,
    book_name,
    employee_name,
    customer_name,
    sold_price,
    sale_date,
    quantity
):

    old_sale = get_sale_by_id(
        sale_id
    )

    if old_sale is None:
        return False

    old_books_id = old_sale[1]
    old_quantity = old_sale[6]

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

    # Return the old sold quantity
    # to the old book first
    increase_book_quantity(
        old_books_id,
        old_quantity
    )

    # Check the new quantity
    if not check_book_quantity(
        books_id,
        quantity
    ):

        # Restore the old situation
        decrease_book_quantity(
            old_books_id,
            old_quantity
        )

        return False

    sql = """UPDATE sales SET
    books_id = ?,
    employees_id = ?,
    customers_id = ?,
    sold_price = ?,
    sale_date = ?,
    quantity = ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            books_id,
            employees_id,
            customers_id,
            sold_price,
            sale_date,
            quantity,
            sale_id
        )
    )

    decrease_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


def delete_sale(sale_id):

    sale = get_sale_by_id(
        sale_id
    )

    if sale is None:
        return False

    books_id = sale[1]
    quantity = sale[6]

    sql = """DELETE FROM sales
    WHERE id = ?"""

    cursor.execute(
        sql,
        (sale_id,)
    )

    increase_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


def search_sales(book_title):

    sql = """SELECT
    sales.id,
    books.title,
    employees.name,
    customers.name,
    sales.sold_price,
    sales.sale_date,
    sales.quantity
    FROM sales
    LEFT JOIN books
        ON sales.books_id = books.id
    LEFT JOIN employees
        ON sales.employees_id = employees.id
    LEFT JOIN customers
        ON sales.customers_id = customers.id
    WHERE books.title LIKE ?"""

    cursor.execute(
        sql,
        ("%" + book_title + "%",)
    )

    return cursor.fetchall()