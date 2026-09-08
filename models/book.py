import sqlite3
from contextlib import closing

from .database import get_connection
from .authors import get_author_id
from .publishers import get_publisher_id


def _resolve_author_and_publisher(author_name, publisher_name):
    """Look up author_id and publisher_id, raising a clear error if missing."""

    author_id = get_author_id(author_name)
    if author_id is None:
        raise ValueError(f"لا يوجد مؤلف باسم '{author_name}'")

    publisher_id = get_publisher_id(publisher_name)
    if publisher_id is None:
        raise ValueError(f"لا يوجد ناشر باسم '{publisher_name}'")

    return author_id, publisher_id


def add_book(title, author_name, publisher_name, sale_price, about):
    """Add a new book to the database. Returns the new book's ID.

    Raises ValueError if the author or publisher name does not exist,
    or if another book already has the exact same title.
    """

    author_id, publisher_id = _resolve_author_and_publisher(author_name, publisher_name)

    sql = """
    INSERT INTO books
        (title, author_id, publisher_id, sale_price, about)
    VALUES (?, ?, ?, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            try:
                cursor = connection.execute(
                    sql,
                    (title, author_id, publisher_id, sale_price, about)
                )
            except sqlite3.IntegrityError as error:
                if "UNIQUE" in str(error):
                    raise ValueError(f"يوجد كتاب آخر بنفس العنوان '{title}'")
                raise

            return cursor.lastrowid


def get_book_id(title):
    """Return the ID of a book by title."""

    sql = """
    SELECT id
    FROM books
    WHERE title = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (title,))
        result = cursor.fetchone()

    if result:
        return result[0]
    return None


def update_book(book_id, title, author_name, publisher_name, sale_price, about):
    """Update an existing book's information.

    Raises ValueError if the author or publisher name does not exist,
    or if another book already has the exact same title.
    """

    author_id, publisher_id = _resolve_author_and_publisher(author_name, publisher_name)

    sql = """
    UPDATE books SET
        title = ?,
        author_id = ?,
        publisher_id = ?,
        sale_price = ?,
        about = ?
    WHERE id = ?
    """
    with closing(get_connection()) as connection:
        with connection:
            try:
                connection.execute(
                    sql,
                    (title, author_id, publisher_id, sale_price, about, book_id)
                )
            except sqlite3.IntegrityError as error:
                if "UNIQUE" in str(error):
                    raise ValueError(f"يوجد كتاب آخر بنفس العنوان '{title}'")
                raise


def get_all_books():
    """Return all books with their authors and publishers."""

    sql = """
    SELECT
        books.id,
        books.title,
        authors.name,
        publishers.name,
        books.sale_price,
        books.quantity
    FROM books
    JOIN authors ON books.author_id = authors.id
    JOIN publishers ON books.publisher_id = publishers.id
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def delete_book(book_id):
    """Delete a book by ID."""

    sql = """
    DELETE
    FROM books
    WHERE id = ?
    """
    with closing(get_connection()) as connection:
        with connection:
            connection.execute(sql, (book_id,))


def search_books(title):
    """Search for books by title."""

    sql = """
    SELECT
        books.id,
        books.title,
        authors.name,
        publishers.name,
        books.sale_price
    FROM books
    JOIN authors ON books.author_id = authors.id
    JOIN publishers ON books.publisher_id = publishers.id
    WHERE books.title LIKE ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + title + "%",))
        return cursor.fetchall()


def get_book_by_id(book_id):
    """Return a book's information by ID."""

    sql = """
    SELECT
        books.title,
        authors.name,
        publishers.name,
        books.sale_price,
        books.about
    FROM books
    JOIN authors ON books.author_id = authors.id
    JOIN publishers ON books.publisher_id = publishers.id
    WHERE books.id = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (book_id,))
        return cursor.fetchone()


def get_book_names():
    """Return all book titles."""

    sql = """
    SELECT title
    FROM books
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return [row[0] for row in cursor.fetchall()]


# =========================================================
# دوال تعمل ضمن معاملة (transaction) قائمة بالفعل - لا تُغيَّر
# تستقبل connection كمعامل لأنها تُستخدم كجزء من عملية أكبر
# (مثل بيع أو إيجار كتاب) يجب أن تنجح أو تفشل معًا بالكامل
# =========================================================

def get_book_quantity(book_id, connection):
    """Return the current quantity of a book by ID."""

    sql = """
    SELECT quantity
    FROM books
    WHERE id = ?
    """

    cursor = connection.execute(sql, (book_id,))
    result = cursor.fetchone()

    if result:
        return result[0]

    return None


def increase_book_quantity(book_id, quantity, connection):
    """Increase the current quantity of a book."""

    sql = """
    UPDATE books
    SET quantity = quantity + ?
    WHERE id = ?
    """

    connection.execute(sql, (quantity, book_id))


def check_book_quantity(book_id, quantity, connection):
    """Check whether a book has enough quantity available."""

    current_quantity = get_book_quantity(book_id, connection)

    if current_quantity is None:
        return False

    if current_quantity < quantity:
        return False

    return True


def decrease_book_quantity(book_id, quantity, connection):
    """Decrease the current quantity of a book."""

    sql = """
    UPDATE books
    SET quantity = quantity - ?
    WHERE id = ?
    """

    connection.execute(sql, (quantity, book_id))
