from models.database import connection ,cursor
from models.authors import get_author_id 
from models.publishers import get_publisher_id
def add_book(title,author_name,publisher_name,sale_price,about):
    authors_id= get_author_id(author_name)
    publishers_id = get_publisher_id(publisher_name)
    sql = """INSERT INTO books
        (title,authors_id,publishers_id,sale_price,about)
        VALUES(?,?,?,?,?)"""
    cursor.execute(sql,
                   (title,
                    authors_id,
                    publishers_id,
                    sale_price,
                    about))
    connection.commit()
def get_books_id(title):
    cursor.execute("""SELECT id FROM books
    WHERE title = ?""", (title,))
    result =cursor.fetchone()
    if result:
        return result[0]
    return None
def update_book(book_id,title,author_name,publisher_name,sale_price,about):
    author_id=get_author_id(author_name)
    publisher_id=get_publisher_id(publisher_name)
    sql="""UPDATE books SET
    title = ?,
    authors_id = ?,
    publishers_id = ?,
    sale_price = ?,
    about = ?
    WHERE id = ?"""
    cursor.execute(sql,
                   (title,
                    author_id,
                    publisher_id,
                    sale_price,
                    about,
                    book_id))
    connection.commit()
def get_all_books():
    sql="""SELECT
    books.id,
    books.title,
    authors.name,
    publishers.name,
    books.sale_price,
    books.quantity 
    FROM books
    LEFT JOIN authors ON books.authors_id=authors.id
    LEFT JOIN publishers ON books.publishers_id=publishers.id"""
    cursor.execute(sql)
    return cursor.fetchall()

def delete_book(book_id):
    sql="""DELETE FROM books WHERE id = ?"""
    cursor.execute(sql,(book_id,))
    connection.commit()
def search_books(title):
    sql="""SELECT
    books.id,
    books.title,
    authors.name,
    publishers.name,
    books.sale_price FROM books
    JOIN authors ON books.authors_id = authors.id
    JOIN publishers ON books.publishers_id = publishers.id
    WHERE books.title LIKE ?"""
    cursor.execute(sql,("%" + title +"%",))
    return cursor.fetchall()

def get_book_by_id(book_id):

    sql="""SELECT
    books.title,
    authors.name,
    publishers.name,
    books.sale_price,
    books.about
    FROM books
    LEFT JOIN authors ON books.authors_id = authors.id
    LEFT JOIN publishers ON books.publishers_id = publishers.id
    WHERE books.id = ?"""

    cursor.execute(sql,(book_id,))
    return cursor.fetchone()

def get_book_names():

    sql = """SELECT title FROM books"""
    cursor.execute(sql)

    return [row[0] for row in cursor.fetchall()]

def get_book_quantity(book_id):

    sql = """SELECT quantity
    FROM books
    WHERE id = ?"""

    cursor.execute(
        sql,
        (book_id,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return None

def increase_book_quantity(book_id, quantity):

    sql = """UPDATE books
    SET quantity = quantity + ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            quantity,
            book_id
        )
    )

def check_book_quantity(book_id, quantity):

    current_quantity = get_book_quantity(book_id)

    if current_quantity is None:
        return False

    if current_quantity < quantity:
        return False

    return True

def decrease_book_quantity(book_id, quantity):

    sql = """UPDATE books
    SET quantity = quantity - ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (quantity, book_id)
    )
