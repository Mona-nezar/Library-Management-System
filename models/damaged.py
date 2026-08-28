
from models.database import connection, cursor

from models.book import (
    get_books_id,
    check_book_quantity,
    increase_book_quantity,
    decrease_book_quantity
)

from models.employees import get_employee_id


# =====================================================
# Add Damage
# =====================================================

def add_damage(
    book_name,
    employee_name,
    damage_date,
    cause_damage,
    quantity
):

    books_id = get_books_id(book_name)
    employees_id = get_employee_id(employee_name)

    if books_id is None:
        return False

    if employees_id is None:
        return False

    if not check_book_quantity(
        books_id,
        quantity
    ):
        return False

    sql = """INSERT INTO damaged
    (
        books_id,
        employees_id,
        damage_date,
        cause_damage,
        quantity
    )
    VALUES (?, ?, ?, ?, ?)"""

    cursor.execute(
        sql,
        (
            books_id,
            employees_id,
            damage_date,
            cause_damage,
            quantity
        )
    )

    decrease_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


# =====================================================
# Get All Damaged
# =====================================================

def get_all_damaged():

    sql = """SELECT
    damaged.id,
    books.title,
    employees.name,
    damaged.damage_date,
    damaged.cause_damage,
    damaged.quantity
    FROM damaged
    LEFT JOIN books
        ON damaged.books_id = books.id
    LEFT JOIN employees
        ON damaged.employees_id = employees.id"""

    cursor.execute(sql)

    return cursor.fetchall()


# =====================================================
# Get Damage By ID
# =====================================================

def get_damage_by_id(damage_id):

    sql = """SELECT
    damaged.id,
    damaged.books_id,
    damaged.employees_id,
    damaged.damage_date,
    damaged.cause_damage,
    damaged.quantity
    FROM damaged
    WHERE damaged.id = ?"""

    cursor.execute(
        sql,
        (damage_id,)
    )

    return cursor.fetchone()


# =====================================================
# Update Damage
# =====================================================

def update_damage(
    damage_id,
    book_name,
    employee_name,
    damage_date,
    cause_damage,
    quantity
):

    old_damage = get_damage_by_id(
        damage_id
    )

    if old_damage is None:
        return False

    old_books_id = old_damage[1]
    old_quantity = old_damage[5]

    books_id = get_books_id(
        book_name
    )

    employees_id = get_employee_id(
        employee_name
    )

    if books_id is None:
        return False

    if employees_id is None:
        return False

    # ---------------------------------------------
    # Return the old damaged quantity first
    # ---------------------------------------------

    increase_book_quantity(
        old_books_id,
        old_quantity
    )

    # ---------------------------------------------
    # Check the new quantity
    # ---------------------------------------------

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

    # ---------------------------------------------
    # Update damage
    # ---------------------------------------------

    sql = """UPDATE damaged SET
    books_id = ?,
    employees_id = ?,
    damage_date = ?,
    cause_damage = ?,
    quantity = ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            books_id,
            employees_id,
            damage_date,
            cause_damage,
            quantity,
            damage_id
        )
    )

    # ---------------------------------------------
    # Remove the new damaged quantity
    # from the books stock
    # ---------------------------------------------

    decrease_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


# =====================================================
# Delete Damage
# =====================================================

def delete_damage(damage_id):

    damage = get_damage_by_id(
        damage_id
    )

    if damage is None:
        return False

    books_id = damage[1]
    quantity = damage[5]

    sql = """DELETE FROM damaged
    WHERE id = ?"""

    cursor.execute(
        sql,
        (damage_id,)
    )

    # Return damaged quantity to stock
    increase_book_quantity(
        books_id,
        quantity
    )

    connection.commit()

    return True


# =====================================================
# Search Damaged
# =====================================================

def search_damaged(book_title):

    sql = """SELECT
    damaged.id,
    books.title,
    employees.name,
    damaged.damage_date,
    damaged.cause_damage,
    damaged.quantity
    FROM damaged
    LEFT JOIN books
        ON damaged.books_id = books.id
    LEFT JOIN employees
        ON damaged.employees_id = employees.id
    WHERE books.title LIKE ?"""

    cursor.execute(
        sql,
        ("%" + book_title + "%",)
    )

    return cursor.fetchall()

