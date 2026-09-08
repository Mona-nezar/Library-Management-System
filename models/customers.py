from contextlib import closing

from .database import get_connection


def add_customer(name, phone_number, email, address):
    """Add a new customer to the database. Returns the new customer's ID."""

    sql = """
    INSERT INTO customers
    (name, phone_number, email, address)
    VALUES (?, ?, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            cursor = connection.execute(sql, (name, phone_number, email, address))
            return cursor.lastrowid


def get_customer_id(name):
    """Return the ID of a customer by name."""

    sql = """
    SELECT id
    FROM customers
    WHERE name = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (name,))
        result = cursor.fetchone()

    if result:
        return result[0]

    return None


def update_customer(customer_id, name, phone_number, email, address):
    """Update an existing customer's information."""

    sql = """
    UPDATE customers SET
        name = ?,
        phone_number = ?,
        email = ?,
        address = ?
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            connection.execute(
                sql,
                (name, phone_number, email, address, customer_id)
            )


def get_all_customers():
    """Return all customers."""

    sql = """
    SELECT
        customers.id,
        customers.name,
        customers.phone_number,
        customers.email,
        customers.address
    FROM customers
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def delete_customer(customer_id):
    """Delete a customer by ID."""

    sql = """
    DELETE
    FROM customers
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            connection.execute(sql, (customer_id,))


def search_customers(name):
    """Search for customers by name."""

    sql = """
    SELECT
        customers.id,
        customers.name,
        customers.phone_number,
        customers.email,
        customers.address
    FROM customers
    WHERE customers.name LIKE ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + name + "%",))
        return cursor.fetchall()


def get_customer_by_id(customer_id):
    """Return a customer by ID."""

    sql = """
    SELECT
        customers.id,
        customers.name,
        customers.phone_number,
        customers.email,
        customers.address
    FROM customers
    WHERE customers.id = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (customer_id,))
        return cursor.fetchone()


def get_customer_names():
    """Return all customer names."""

    sql = """
    SELECT name
    FROM customers
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return [row[0] for row in cursor.fetchall()]
