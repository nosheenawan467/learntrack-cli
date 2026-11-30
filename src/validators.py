
from datetime import date


def get_required_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty.")


def get_positive_id(prompt):
    while True:
        try:
            value = int(input(prompt))

            if value > 0:
                return value

            print("ID must be greater than zero.")

        except ValueError:
            print("Please enter a valid numeric ID.")


def get_optional_date(prompt):
    while True:
        value = input(prompt).strip()

        if not value:
            return None

        try:
            return date.fromisoformat(value)

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
