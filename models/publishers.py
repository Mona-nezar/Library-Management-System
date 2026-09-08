from contextlib import closing

from .database import get_connection


def add_publisher(name, email, phone_number, address):
    """Add a new publisher to the database. Returns the new publisher's ID."""

    sql = """
    INSERT INTO publishers
    (name, email, phone_number, address)
    VALUES (?, ?, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            cursor = connection.execute(sql, (name, email, phone_number, address))
            return cursor.lastrowid


def get_publisher_id(name):
    """Return the ID of a publisher by name."""

    sql = """
    SELECT id
    FROM publishers
    WHERE name = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (name,))
        result = cursor.fetchone()

    if result:
        return result[0]

    return None


def update_publisher(publisher_id, name, email, phone_number, address):
    """Update an existing publisher's information."""

    sql = """
    UPDATE publishers SET
        name = ?,
        email = ?,
        phone_number = ?,
        address = ?
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            connection.execute(
                sql,
                (name, email, phone_number, address, publisher_id)
            )


def get_publisher_names():
    """Return all publisher names."""

    sql = """
    SELECT name
    FROM publishers
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return [row[0] for row in cursor.fetchall()]


def get_all_publishers():
    """Return all publishers."""

    sql = """
    SELECT
        publishers.id,
        publishers.name,
        publishers.email,
        publishers.phone_number,
        publishers.address
    FROM publishers
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def delete_publisher(publisher_id):
    """Delete a publisher by ID."""

    sql = """
    DELETE FROM publishers
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            connection.execute(sql, (publisher_id,))


def search_publishers(name):
    """Search for publishers by name."""

    sql = """
    SELECT
        publishers.id,
        publishers.name,
        publishers.email,
        publishers.phone_number,
        publishers.address
    FROM publishers
    WHERE publishers.name LIKE ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + name + "%",))
        return cursor.fetchall()


def get_publisher_by_id(publisher_id):
    """Return a publisher by ID."""

    sql = """
    SELECT
        publishers.id,
        publishers.name,
        publishers.email,
        publishers.phone_number,
        publishers.address
    FROM publishers
    WHERE publishers.id = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (publisher_id,))
        return cursor.fetchone()
