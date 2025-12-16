"""
Keyboards for master interface.
"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from typing import List


def get_master_main_menu_kb() -> ReplyKeyboardMarkup:
    """Main menu keyboard for masters."""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="📋 Мои записи")
    )
    builder.row(
        KeyboardButton(text="📅 Мой график работы"),
        KeyboardButton(text="📊 Статистика")
    )
    builder.row(
        KeyboardButton(text="⭐ Мои отзывы"),
        KeyboardButton(text="👤 Мой профиль")
    )
    builder.row(
        KeyboardButton(text="🔔 Уведомления")
    )
    return builder.as_markup(resize_keyboard=True)


def get_appointments_view_kb() -> InlineKeyboardMarkup:
    """Keyboard to choose appointments view."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📅 Сегодня", callback_data="apts_today"),
        InlineKeyboardButton(text="📆 Неделя", callback_data="apts_week")
    )
    builder.row(
        InlineKeyboardButton(text="📋 Все", callback_data="apts_all")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="master_menu")
    )
    return builder.as_markup()


def get_master_appointments_kb(appointments: List[tuple]) -> InlineKeyboardMarkup:
    """
    Keyboard with master's appointments.
    appointments: List of tuples (appointment_id, date, time, client_name, service, status)
    """
    builder = InlineKeyboardBuilder()
    for apt_id, apt_date, apt_time, client, service, status in appointments:
        status_icon = "⏳" if status == "pending" else "✅" if status == "confirmed" else "✔️"
        builder.row(
            InlineKeyboardButton(
                text=f"{status_icon} {apt_date} {apt_time} - {client} ({service})",
                callback_data=f"master_view_apt:{apt_id}"
            )
        )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="my_appointments_master")
    )
    return builder.as_markup()


def get_master_appointment_actions_kb(appointment_id: int, status: str) -> InlineKeyboardMarkup:
    """Keyboard with actions for master on appointment."""
    builder = InlineKeyboardBuilder()

    if status == "pending":
        builder.row(
            InlineKeyboardButton(text="✅ Подтвердить", callback_data=f"master_confirm:{appointment_id}")
        )

    if status in ["pending", "confirmed"]:
        builder.row(
            InlineKeyboardButton(text="❌ Отменить", callback_data=f"master_cancel:{appointment_id}")
        )
        builder.row(
            InlineKeyboardButton(text="✏️ Изменить время", callback_data=f"master_reschedule:{appointment_id}")
        )

    if status == "confirmed":
        builder.row(
            InlineKeyboardButton(text="✔️ Отметить выполненной", callback_data=f"master_complete:{appointment_id}")
        )

    builder.row(
        InlineKeyboardButton(text="📞 Связаться с клиентом", callback_data=f"contact_client:{appointment_id}")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_apts_master")
    )
    return builder.as_markup()


def get_schedule_days_kb() -> InlineKeyboardMarkup:
    """Keyboard to select day of week for schedule."""
    builder = InlineKeyboardBuilder()
    days = [
        ("Понедельник", 0),
        ("Вторник", 1),
        ("Среда", 2),
        ("Четверг", 3),
        ("Пятница", 4),
        ("Суббота", 5),
        ("Воскресенье", 6)
    ]

    for day_name, day_num in days:
        builder.row(
            InlineKeyboardButton(text=day_name, callback_data=f"schedule_day:{day_num}")
        )

    builder.row(
        InlineKeyboardButton(text="➕ Добавить отпуск/выходной", callback_data="add_day_off")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="master_menu")
    )
    return builder.as_markup()


def get_working_status_kb(day: int) -> InlineKeyboardMarkup:
    """Keyboard to set working status for a day."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✅ Работаю", callback_data=f"work_yes:{day}"),
        InlineKeyboardButton(text="❌ Выходной", callback_data=f"work_no:{day}")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="my_schedule")
    )
    return builder.as_markup()


def get_slot_duration_kb() -> InlineKeyboardMarkup:
    """Keyboard to select slot duration."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="30 минут", callback_data="duration:30"),
        InlineKeyboardButton(text="45 минут", callback_data="duration:45")
    )
    builder.row(
        InlineKeyboardButton(text="60 минут", callback_data="duration:60"),
        InlineKeyboardButton(text="90 минут", callback_data="duration:90")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="my_schedule")
    )
    return builder.as_markup()


def get_stats_period_kb() -> InlineKeyboardMarkup:
    """Keyboard to select statistics period."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📅 День", callback_data="stats_day"),
        InlineKeyboardButton(text="📆 Неделя", callback_data="stats_week")
    )
    builder.row(
        InlineKeyboardButton(text="📊 Месяц", callback_data="stats_month"),
        InlineKeyboardButton(text="📈 Год", callback_data="stats_year")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="master_menu")
    )
    return builder.as_markup()


def get_reviews_filter_kb() -> InlineKeyboardMarkup:
    """Keyboard to filter reviews."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="⭐⭐⭐⭐⭐ (5)", callback_data="reviews_filter:5"),
        InlineKeyboardButton(text="⭐⭐⭐⭐ (4)", callback_data="reviews_filter:4")
    )
    builder.row(
        InlineKeyboardButton(text="⭐⭐⭐ (3)", callback_data="reviews_filter:3"),
        InlineKeyboardButton(text="⭐⭐ (2)", callback_data="reviews_filter:2")
    )
    builder.row(
        InlineKeyboardButton(text="⭐ (1)", callback_data="reviews_filter:1"),
        InlineKeyboardButton(text="📋 Все", callback_data="reviews_filter:all")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="master_menu")
    )
    return builder.as_markup()


def get_profile_edit_kb() -> InlineKeyboardMarkup:
    """Keyboard for master profile editing."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✏️ Специализация", callback_data="edit_specialization")
    )
    builder.row(
        InlineKeyboardButton(text="📝 Описание", callback_data="edit_description")
    )
    builder.row(
        InlineKeyboardButton(text="📷 Фото", callback_data="edit_photo")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="master_menu")
    )
    return builder.as_markup()
