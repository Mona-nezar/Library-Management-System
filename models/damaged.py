from contextlib import closing

from .database import get_connection
from .book import (
    get_book_id,
    check_book_quantity,
    increase_book_quantity,
    decrease_book_quantity
)
from .employees import get_employee_id


def add_damage(book_name, employee_name, damage_date, cause_damage, quantity):
    """Add a damaged book record and decrease its stock quantity."""

    book_id = get_book_id(book_name)
    employee_id = get_employee_id(employee_name)

    if book_id is None:
        return False

    if employee_id is None:
        return False

    sql = """
    INSERT INTO damaged
        (book_id, employee_id, damage_date, cause_damage, quantity)
    VALUES (?, ?, ?, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            if not check_book_quantity(book_id, quantity, connection):
                return False

            connection.execute(
                sql,
                (book_id, employee_id, damage_date, cause_damage, quantity)
            )

            decrease_book_quantity(book_id, quantity, connection)

            return True


def get_all_damaged():
    """Return all damaged book records."""

    sql = """
    SELECT
        damaged.id,
        books.title,
        employees.name,
        damaged.damage_date,
        damaged.cause_damage,
        damaged.quantity
    FROM damaged
    JOIN books ON damaged.book_id = books.id
    JOIN employees ON damaged.employee_id = employees.id
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def get_damage_by_id(damage_id):
    """Return a damaged book record by ID."""

    sql = """
    SELECT
        damaged.id,
        damaged.book_id,
        damaged.employee_id,
        damaged.damage_date,
        damaged.cause_damage,
        damaged.quantity
    FROM damaged
    WHERE damaged.id = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (damage_id,))
        return cursor.fetchone()


def update_damage(damage_id, book_name, employee_name, damage_date, cause_damage, quantity):
    """Update a damaged book record and adjust the book stock quantity."""

    old_damage = get_damage_by_id(damage_id)

    if old_damage is None:
        return False

    old_book_id = old_damage[1]
    old_quantity = old_damage[5]

    book_id = get_book_id(book_name)
    employee_id = get_employee_id(employee_name)

    if book_id is None:
        return False

    if employee_id is None:
        return False

    sql = """
    UPDATE damaged SET
        book_id = ?,
        employee_id = ?,
        damage_date = ?,
        cause_damage = ?,
        quantity = ?
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            # نعيد الكمية القديمة أولًا للمخزون
            increase_book_quantity(old_book_id, old_quantity, connection)

            if not check_book_quantity(book_id, quantity, connection):
                # الكمية الجديدة غير كافية: نتراجع عن الاستعادة السابقة
                decrease_book_quantity(old_book_id, old_quantity, connection)
                return False

            connection.execute(
                sql,
                (book_id, employee_id, damage_date, cause_damage, quantity, damage_id)
            )

            decrease_book_quantity(book_id, quantity, connection)

            return True


def delete_damage(damage_id):
    """Delete a damaged book record and restore its quantity to stock."""

    damage = get_damage_by_id(damage_id)

    if damage is None:
        return False

    book_id = damage[1]
    quantity = damage[5]

    sql = """
    DELETE
    FROM damaged
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            connection.execute(sql, (damage_id,))
            increase_book_quantity(book_id, quantity, connection)

    return True


def search_damaged(book_title):
    """Search damaged book records by book title."""

    sql = """
    SELECT
        damaged.id,
        books.title,
        employees.name,
        damaged.damage_date,
        damaged.cause_damage,
        damaged.quantity
    FROM damaged
    JOIN books ON damaged.book_id = books.id
    JOIN employees ON damaged.employee_id = employees.id
    WHERE books.title LIKE ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + book_title + "%",))
        return cursor.fetchall()
