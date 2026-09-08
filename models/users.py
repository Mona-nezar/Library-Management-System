from contextlib import closing

from .database import get_connection


def add_user(username, hashed_password):
    """Add a new user. Expects an ALREADY-HASHED password - never
    call this with a plain-text password directly.
    Returns the new user's ID.
    """

    sql = """
    INSERT INTO users (username, hashed_password)
    VALUES (?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            cursor = connection.execute(sql, (username, hashed_password))
            return cursor.lastrowid


def get_user_by_username(username):
    """Return (id, username, hashed_password) for a user, or None
    if no user with this username exists.
    """

    sql = """
    SELECT
        users.id,
        users.username,
        users.hashed_password
    FROM users
    WHERE users.username = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (username,))
        return cursor.fetchone()
