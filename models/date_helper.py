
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

    return [
        str(day)
        for day in range(1, 32)
    ]


def get_months():

    return [
        month[1]
        for month in MONTHS
    ]


def get_years():

    current_year = date.today().year

    return [
        str(year)
        for year in range(
            current_year - 5,
            current_year + 6
        )
    ]


def get_month_number(month_name):

    for number, name in MONTHS:

        if name == month_name:
            return number

    return None


def build_date(day, month_name, year):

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

    today = date.today()

    return (
        str(today.day),
        MONTHS[today.month - 1][1],
        str(today.year)
    )

