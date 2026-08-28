from models.database import connection ,cursor
def add_author(name,nationality,about):
    sql = """INSERT INTO authors
    (name,nationality,about)
    VALUES(? ,? ,?)"""
    cursor.execute(sql,
                    (name,
                    nationality,
                    about))
    connection.commit()
def get_author_id(name):
    cursor.execute("""SELECT id FROM authors
    WHERE name = ? """, (name,))
    result = cursor.fetchone()
    if result:
        return result[0]
    return None
def update_author(author_id,name,nationality,about):
    sql=("""UPDATE authors SET
    name = ?,
    nationality = ?,
    about = ?
    WHERE id = ?""")
    cursor.execute(sql,
                   (name,
                    nationality,
                    about,
                    author_id))
    connection.commit()

def get_author_names():
    sql="""SELECT name FROM authors"""
    cursor.execute(sql)
    return[row[0] for row in cursor.fetchall()]

def get_all_authors():
    sql="""SELECT
    authors.id,
    authors.name,
    authors.nationality FROM authors"""
    cursor.execute(sql)
    return cursor.fetchall()
def delete_author(author_id):
    sql="""DELETE FROM authors WHERE id = ?"""
    cursor.execute(sql,(author_id,))
    connection.commit()
def search_authors(name):
    sql="""SELECT
    authors.id,
    authors.name,
    authors.nationality 
    FROM authors
    WHERE authors.name LIKE ?"""
    cursor.execute(sql,("%" + name +"%",))
    return cursor.fetchall()

def get_author_by_id(author_id):

    sql = """SELECT
    authors.id,
    authors.name,
    authors.nationality,
    authors.about
    FROM authors
    WHERE authors.id = ?"""

    cursor.execute(sql, (author_id,))
    return cursor.fetchone()