"""
Validators for user input.
"""
import re
from datetime import datetime, time
from typing import Optional, Tuple


def validate_phone_number(phone: str) -> Tuple[bool, Optional[str]]:
    """
    Validate phone number format.

    Args:
        phone: Phone number string

    Returns:
        Tuple of (is_valid, error_message)
    """
    # Remove all non-digit characters
    digits = re.sub(r'\D', '', phone)

    if len(digits) < 10:
        return False, "Номер телефона слишком короткий"

    if len(digits) > 12:
        return False, "Номер телефона слишком длинный"

    return True, None


def validate_name(name: str) -> Tuple[bool, Optional[str]]:
    """
    Validate user name.

    Args:
        name: User name string

    Returns:
        Tuple of (is_valid, error_message)
    """
    if len(name) < 2:
        return False, "Имя слишком короткое"

    if len(name) > 100:
        return False, "Имя слишком длинное"

    # Check if name contains at least one letter
    if not re.search(r'[a-zA-Zа-яА-Я]', name):
        return False, "Имя должно содержать буквы"

    return True, None


def validate_time_format(time_str: str) -> Tuple[bool, Optional[time]]:
    """
    Validate time format (HH:MM).

    Args:
        time_str: Time string in format HH:MM

    Returns:
        Tuple of (is_valid, time_object or None)
    """
    try:
        time_obj = datetime.strptime(time_str, "%H:%M").time()
        return True, time_obj
    except ValueError:
        return False, None


def validate_rating(rating: str) -> Tuple[bool, Optional[int]]:
    """
    Validate rating (1-5).

    Args:
        rating: Rating string

    Returns:
        Tuple of (is_valid, rating_int or None)
    """
    try:
        rating_int = int(rating)
        if 1 <= rating_int <= 5:
            return True, rating_int
        return False, None
    except ValueError:
        return False, None


def validate_price(price: str) -> Tuple[bool, Optional[float]]:
    """
    Validate price format.

    Args:
        price: Price string

    Returns:
        Tuple of (is_valid, price_float or None)
    """
    try:
        price_float = float(price.replace(',', '.'))
        if price_float < 0:
            return False, None
        return True, price_float
    except ValueError:
        return False, None


def validate_duration(duration: str) -> Tuple[bool, Optional[int]]:
    """
    Validate duration in minutes.

    Args:
        duration: Duration string

    Returns:
        Tuple of (is_valid, duration_int or None)
    """
    try:
        duration_int = int(duration)
        if duration_int <= 0:
            return False, None
        if duration_int > 480:  # Max 8 hours
            return False, None
        return True, duration_int
    except ValueError:
        return False, None
