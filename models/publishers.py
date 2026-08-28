from models.database import connection, cursor


def add_publisher(name, email, phone_number, address):

    sql = """INSERT INTO publishers
    (name, email, phone_number, address)
    VALUES (?, ?, ?, ?)"""

    cursor.execute(
        sql,
        (
            name,
            email,
            phone_number,
            address
        )
    )

    connection.commit()


def get_publisher_id(name):

    sql = """SELECT id FROM publishers
    WHERE name = ?"""

    cursor.execute(
        sql,
        (name,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return None


def update_publisher(
        publisher_id,
        name,
        email,
        phone_number,
        address):

    sql = """UPDATE publishers SET
    name = ?,
    email = ?,
    phone_number = ?,
    address = ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            name,
            email,
            phone_number,
            address,
            publisher_id
        )
    )

    connection.commit()


def get_publisher_names():

    sql = """SELECT name FROM publishers"""

    cursor.execute(sql)

    return [row[0] for row in cursor.fetchall()]


def get_all_publishers():

    sql = """SELECT
    publishers.id,
    publishers.name,
    publishers.email,
    publishers.phone_number,
    publishers.address
    FROM publishers"""

    cursor.execute(sql)

    return cursor.fetchall()


def delete_publisher(publisher_id):

    sql = """DELETE FROM publishers
    WHERE id = ?"""

    cursor.execute(
        sql,
        (publisher_id,)
    )

    connection.commit()


def search_publishers(name):

    sql = """SELECT
    publishers.id,
    publishers.name,
    publishers.email,
    publishers.phone_number,
    publishers.address
    FROM publishers
    WHERE publishers.name LIKE ?"""

    cursor.execute(
        sql,
        ("%" + name + "%",)
    )

    return cursor.fetchall()


def get_publisher_by_id(publisher_id):

    sql = """SELECT
    publishers.id,
    publishers.name,
    publishers.email,
    publishers.phone_number,
    publishers.address
    FROM publishers
    WHERE publishers.id = ?"""

    cursor.execute(
        sql,
        (publisher_id,)
    )

    return cursor.fetchone()

def get_publisher_names():

    sql = """SELECT name FROM publishers"""
    cursor.execute(sql)

    return [row[0] for row in cursor.fetchall()]

