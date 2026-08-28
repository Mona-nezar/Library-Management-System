from models.database import connection, cursor


def add_customer(name, phone_number, email, address):

    sql = """INSERT INTO customers
    (name, phone_number, email, address)
    VALUES (?, ?, ?, ?)"""

    cursor.execute(
        sql,
        (
            name,
            phone_number,
            email,
            address
        )
    )

    connection.commit()


def get_customer_id(name):

    cursor.execute(
        """SELECT id FROM customers
        WHERE name = ?""",
        (name,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return None


def update_customer(
    customer_id,
    name,
    phone_number,
    email,
    address
):

    sql = """UPDATE customers SET
    name = ?,
    phone_number = ?,
    email = ?,
    address = ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            name,
            phone_number,
            email,
            address,
            customer_id
        )
    )

    connection.commit()


def get_all_customers():

    sql = """SELECT
    customers.id,
    customers.name,
    customers.phone_number,
    customers.email,
    customers.address
    FROM customers"""

    cursor.execute(sql)

    return cursor.fetchall()


def delete_customer(customer_id):

    sql = """DELETE FROM customers
    WHERE id = ?"""

    cursor.execute(
        sql,
        (customer_id,)
    )

    connection.commit()


def search_customers(name):

    sql = """SELECT
    customers.id,
    customers.name,
    customers.phone_number,
    customers.email,
    customers.address
    FROM customers
    WHERE customers.name LIKE ?"""

    cursor.execute(
        sql,
        ("%" + name + "%",)
    )

    return cursor.fetchall()


def get_customer_by_id(customer_id):

    sql = """SELECT
    customers.id,
    customers.name,
    customers.phone_number,
    customers.email,
    customers.address
    FROM customers
    WHERE customers.id = ?"""

    cursor.execute(
        sql,
        (customer_id,)
    )

    return cursor.fetchone()

def get_customer_names():

    sql = """SELECT name FROM customers"""
    cursor.execute(sql)

    return [row[0] for row in cursor.fetchall()]