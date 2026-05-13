from datetime import datetime, timedelta
import random
import re


def get_days_from_today(date):
    """
    Calculates the number of days between the given date and today's date.

    Args:
        date (str): Date in format YYYY-MM-DD.

    Returns:
        int | None: Number of days from the given date to today.
                    Returns None if the date format is invalid.
    """
    try:
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()

        difference = today - given_date
        return difference.days

    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD")
        return None


def get_numbers_ticket(min, max, quantity):
    """
    Generates a sorted list of unique random numbers for a lottery ticket.

    Args:
        min (int): Minimum number in the range. Must be at least 1.
        max (int): Maximum number in the range. Must be no more than 1000.
        quantity (int): Number of unique numbers to generate.

    Returns:
        list[int]: Sorted list of unique random numbers.
                   Returns an empty list if parameters are invalid.
    """
    if min < 1:
        return []

    if max > 1000:
        return []

    if min > max:
        return []

    if quantity < 1:
        return []

    if quantity > max - min + 1:
        return []

    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)


def normalize_phone(phone_number):
    """
    Normalizes a Ukrainian phone number to the international format.

    Args:
        phone_number (str): Phone number in any common format.

    Returns:
        str: Normalized phone number.
    """
    cleaned_number = re.sub(r"[^\d+]", "", phone_number.strip())

    if cleaned_number.startswith("+"):
        digits = re.sub(r"\D", "", cleaned_number[1:])
        return f"+{digits}"

    digits = re.sub(r"\D", "", cleaned_number)

    if digits.startswith("380"):
        return f"+{digits}"

    return f"+38{digits}"


def get_upcoming_birthdays(users):
    """
    Finds users whose birthdays are today or within the next 7 days.
    If birthday falls on Saturday or Sunday, congratulation date moves to Monday.

    Args:
        users (list[dict]): List of users with name and birthday keys.
                            Birthday format must be YYYY.MM.DD.

    Returns:
        list[dict]: List of dictionaries with name and congratulation_date.
    """
    today = datetime.today().date()
    upcoming_birthdays = []

    for user in users:
        try:
            birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        except (ValueError, KeyError):
            continue

        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday.replace(year=today.year + 1)

        days_until_birthday = (birthday_this_year - today).days

        if 0 <= days_until_birthday <= 7:
            congratulation_date = birthday_this_year

            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)

            elif congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)

            upcoming_birthdays.append(
                {
                    "name": user["name"],
                    "congratulation_date": congratulation_date.strftime("%Y.%m.%d"),
                }
            )

    return upcoming_birthdays


