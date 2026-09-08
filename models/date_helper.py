from datetime import date

MONTHS = [
    ("01", "January"),
    ("02", "February"),
    ("03", "March"),
    ("04", "April"),
    ("05", "May"),
    ("06", "June"),
    ("07", "July"),
    ("08", "August"),
    ("09", "September"),
    ("10", "October"),
    ("11", "November"),
    ("12", "December")
]

def get_days():
    """Return the available days from 1 to 31."""

    return [
        str(day)
        for day in range(1, 32)
    ]

def get_months():
    """Return the names of all months."""

    return [
        month[1]
        for month in MONTHS
    ]

def get_years():
    """Return a list of years around the current year."""

    current_year = date.today().year

    return [
        str(year)
        for year in range(
            current_year - 5,
            current_year + 6
        )
    ]

def get_month_number(month_name):
    """Return the month number for a given month name."""

    for number, name in MONTHS:

        if name == month_name:
            return number

    return None

def build_date(day, month_name, year):
    """Build and validate a date from day, month, and year values."""

    month_number = get_month_number(
        month_name
    )

    if month_number is None:
        return None

    try:

        selected_date = date(
            int(year),
            int(month_number),
            int(day)
        )

    except ValueError:

        return None

    return selected_date.strftime(
        "%Y-%m-%d"
    )

def get_today_values():
    """Return today's day, month name, and year."""

    today = date.today()

    return (
        str(today.day),
        MONTHS[today.month - 1][1],
        str(today.year)
    )

