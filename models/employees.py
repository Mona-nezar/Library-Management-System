from contextlib import closing

from .database import get_connection


def add_employee(name, job_title, phone_number, address, email, hire_date):
    """Add a new employee to the database. Returns the new employee's ID."""

    sql = """
    INSERT INTO employees
    (name, job_title, phone_number, address, email, hire_date)
    VALUES (?, ?, ?, ?, ?, ?)
    """

    with closing(get_connection()) as connection:
        with connection:
            cursor = connection.execute(
                sql,
                (name, job_title, phone_number, address, email, hire_date)
            )
            return cursor.lastrowid


def get_employee_id(name):
    """Return the ID of an employee by name."""

    sql = """
    SELECT id
    FROM employees
    WHERE name = ?
    """
    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (name,))
        result = cursor.fetchone()

    if result:
        return result[0]

    return None


def update_employee(employee_id, name, job_title, phone_number, address, email, hire_date):
    """Update an employee's information by ID."""

    sql = """
    UPDATE employees SET
        name = ?,
        job_title = ?,
        phone_number = ?,
        address = ?,
        email = ?,
        hire_date = ?
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            connection.execute(
                sql,
                (name, job_title, phone_number, address, email, hire_date, employee_id)
            )


def get_all_employees():
    """Return all employees."""

    sql = """
    SELECT
        employees.id,
        employees.name,
        employees.job_title,
        employees.phone_number,
        employees.address,
        employees.email,
        employees.hire_date
    FROM employees
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return cursor.fetchall()


def delete_employee(employee_id):
    """Delete an employee by ID."""

    sql = """
    DELETE
    FROM employees
    WHERE id = ?
    """

    with closing(get_connection()) as connection:
        with connection:
            connection.execute(sql, (employee_id,))


def search_employees(name):
    """Search employees by name."""

    sql = """
    SELECT
        employees.id,
        employees.name,
        employees.job_title,
        employees.phone_number,
        employees.address,
        employees.email,
        employees.hire_date
    FROM employees
    WHERE employees.name LIKE ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, ("%" + name + "%",))
        return cursor.fetchall()


def get_employee_by_id(employee_id):
    """Return an employee record by ID."""

    sql = """
    SELECT
        employees.id,
        employees.name,
        employees.job_title,
        employees.phone_number,
        employees.address,
        employees.email,
        employees.hire_date
    FROM employees
    WHERE employees.id = ?
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql, (employee_id,))
        return cursor.fetchone()


def get_employee_names():
    """Return a list of all employee names."""

    sql = """
    SELECT name
    FROM employees
    """

    with closing(get_connection()) as connection:
        cursor = connection.execute(sql)
        return [row[0] for row in cursor.fetchall()]
