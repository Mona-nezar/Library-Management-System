from models.database import connection, cursor


def add_employee(
    name,
    job_title,
    phone_number,
    address,
    email,
    hire_date
):

    sql = """INSERT INTO employees
    (name, job_title, phone_number, address, email, hire_date)
    VALUES (?, ?, ?, ?, ?, ?)"""

    cursor.execute(
        sql,
        (
            name,
            job_title,
            phone_number,
            address,
            email,
            hire_date
        )
    )

    connection.commit()


def get_employee_id(name):

    cursor.execute(
        """SELECT id FROM employees
        WHERE name = ?""",
        (name,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return None


def update_employee(
    employee_id,
    name,
    job_title,
    phone_number,
    address,
    email,
    hire_date
):

    sql = """UPDATE employees SET
    name = ?,
    job_title = ?,
    phone_number = ?,
    address = ?,
    email = ?,
    hire_date = ?
    WHERE id = ?"""

    cursor.execute(
        sql,
        (
            name,
            job_title,
            phone_number,
            address,
            email,
            hire_date,
            employee_id
        )
    )

    connection.commit()


def get_all_employees():

    sql = """SELECT
    employees.id,
    employees.name,
    employees.job_title,
    employees.phone_number,
    employees.address,
    employees.email,
    employees.hire_date
    FROM employees"""

    cursor.execute(sql)

    return cursor.fetchall()


def delete_employee(employee_id):

    sql = """DELETE FROM employees
    WHERE id = ?"""

    cursor.execute(
        sql,
        (employee_id,)
    )

    connection.commit()


def search_employees(name):

    sql = """SELECT
    employees.id,
    employees.name,
    employees.job_title,
    employees.phone_number,
    employees.address,
    employees.email,
    employees.hire_date
    FROM employees
    WHERE employees.name LIKE ?"""

    cursor.execute(
        sql,
        ("%" + name + "%",)
    )

    return cursor.fetchall()


def get_employee_by_id(employee_id):

    sql = """SELECT
    employees.id,
    employees.name,
    employees.job_title,
    employees.phone_number,
    employees.address,
    employees.email,
    employees.hire_date
    FROM employees
    WHERE employees.id = ?"""

    cursor.execute(
        sql,
        (employee_id,)
    )

    return cursor.fetchone()

def get_employee_names():

    sql = """SELECT name FROM employees"""
    cursor.execute(sql)

    return [row[0] for row in cursor.fetchall()]