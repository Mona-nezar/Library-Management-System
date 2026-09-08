from contextlib import closing

from .database import get_connection


def add_author(name, nationality, about):
    """Add a new author to the database. Returns the new author's ID."""

    sql = """
    INSERT INTO authors (name, nationality, about)
    VALUES (?, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            cursor = connection.execute(sql, (name, nationality, about))
            return cursor.lastrowid


def get_author_id(name):
    """Return the ID of an author by name."""

    sql = """
    SELECT id
    FROM authors
    WHERE name = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (name,))
        result = cursor.fetchone()

    if result:
        return result[0]
    return None


def update_author(author_id, name, nationality, about):
    """Update an existing author's information."""

    sql = """
    UPDATE authors SET
    name = ?,
    nationality = ?,
    about = ?
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            connection.execute(sql, (name, nationality, about, author_id))


def get_author_names():
    """Return all author names."""

    sql = """
    SELECT name
    FROM authors
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return [row[0] for row in cursor.fetchall()]


def get_all_authors():
    """Return all authors."""

    sql = """
    SELECT
        authors.id,
        authors.name,
        authors.nationality
    FROM authors
    """
    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def delete_author(author_id):
    """Delete an author by ID."""

    sql = """
    DELETE FROM authors
    WHERE id = ?
    """
    with closing(get_connection()) as connection:
        with connection:
            connection.execute(sql, (author_id,))


def search_authors(name):
    """Search for authors by name."""

    sql = """
    SELECT
        authors.id,
        authors.name,
        authors.nationality
    FROM authors
    WHERE authors.name LIKE ?
    """
    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + name + "%",))
        return cursor.fetchall()


def get_author_by_id(author_id):
    """Return an author by ID."""

    sql = """
    SELECT
        authors.id,
        authors.name,
        authors.nationality,
        authors.about
    FROM authors
    WHERE authors.id = ?
    """
    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (author_id,))
        return cursor.fetchone()
