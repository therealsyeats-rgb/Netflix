"""
Calendar keyboard for date selection.
"""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from datetime import datetime, timedelta
from typing import Optional
import calendar


def create_calendar_keyboard(
    year: int,
    month: int,
    available_dates: Optional[list] = None
) -> InlineKeyboardMarkup:
    """
    Create an inline calendar keyboard.

    Args:
        year: Year for the calendar
        month: Month for the calendar
        available_dates: List of available dates (optional)

    Returns:
        InlineKeyboardMarkup with calendar
    """
    builder = InlineKeyboardBuilder()

    # Month and year header
    month_name = calendar.month_name[month]
    builder.row(
        InlineKeyboardButton(
            text=f"{month_name} {year}",
            callback_data="calendar:ignore"
        )
    )

    # Navigation buttons
    builder.row(
        InlineKeyboardButton(text="◀️", callback_data=f"calendar:prev:{year}:{month}"),
        InlineKeyboardButton(text="▶️", callback_data=f"calendar:next:{year}:{month}")
    )

    # Days of week header
    days_names = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    for day_name in days_names:
        builder.add(InlineKeyboardButton(text=day_name, callback_data="calendar:ignore"))
    builder.adjust(7)

    # Calendar days
    month_calendar = calendar.monthcalendar(year, month)
    today = datetime.now().date()

    for week in month_calendar:
        row_buttons = []
        for day in week:
            if day == 0:
                # Empty cell
                row_buttons.append(
                    InlineKeyboardButton(text=" ", callback_data="calendar:ignore")
                )
            else:
                current_date = datetime(year, month, day).date()
                is_past = current_date < today

                # Check if date is available
                is_available = True
                if available_dates is not None:
                    is_available = current_date in available_dates

                if is_past:
                    # Past date - disabled
                    row_buttons.append(
                        InlineKeyboardButton(text=f"❌{day}", callback_data="calendar:ignore")
                    )
                elif not is_available:
                    # Not available date
                    row_buttons.append(
                        InlineKeyboardButton(text=f"⚪{day}", callback_data="calendar:ignore")
                    )
                elif current_date == today:
                    # Today
                    row_buttons.append(
                        InlineKeyboardButton(
                            text=f"🔵{day}",
                            callback_data=f"calendar:select:{year}:{month}:{day}"
                        )
                    )
                else:
                    # Available date
                    row_buttons.append(
                        InlineKeyboardButton(
                            text=f"✅{day}",
                            callback_data=f"calendar:select:{year}:{month}:{day}"
                        )
                    )

        for button in row_buttons:
            builder.add(button)
        builder.adjust(7)

    # Back button
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="calendar:back")
    )

    return builder.as_markup()


def get_month_selection_keyboard(year: int) -> InlineKeyboardMarkup:
    """Create keyboard for month selection."""
    builder = InlineKeyboardBuilder()

    builder.row(
        InlineKeyboardButton(text=f"Выберите месяц ({year})", callback_data="calendar:ignore")
    )

    months = [
        "Январь", "Февраль", "Март", "Апрель",
        "Май", "Июнь", "Июль", "Август",
        "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"
    ]

    for i, month_name in enumerate(months, 1):
        builder.row(
            InlineKeyboardButton(
                text=month_name,
                callback_data=f"calendar:month:{year}:{i}"
            )
        )

    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="calendar:back")
    )

    return builder.as_markup()
