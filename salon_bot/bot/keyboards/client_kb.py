"""
Keyboards for client interface.
"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from typing import List


def get_main_menu_kb() -> ReplyKeyboardMarkup:
    """Main menu keyboard for clients."""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="📅 Записаться на процедуру")
    )
    builder.row(
        KeyboardButton(text="📋 Мои записи"),
        KeyboardButton(text="⏰ История посещений")
    )
    builder.row(
        KeyboardButton(text="⭐ Оставить отзыв"),
        KeyboardButton(text="👤 Мой профиль")
    )
    builder.row(
        KeyboardButton(text="ℹ️ О салоне"),
        KeyboardButton(text="📞 Контакты")
    )
    return builder.as_markup(resize_keyboard=True)


def get_phone_request_kb() -> ReplyKeyboardMarkup:
    """Keyboard to request phone number."""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="📱 Поделиться контактом", request_contact=True)
    )
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def get_consent_kb() -> InlineKeyboardMarkup:
    """Keyboard for privacy policy consent."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✅ Согласен", callback_data="consent_yes"),
        InlineKeyboardButton(text="❌ Не согласен", callback_data="consent_no")
    )
    return builder.as_markup()


def get_services_kb(services: List[tuple]) -> InlineKeyboardMarkup:
    """
    Keyboard with services.
    services: List of tuples (service_id, name, price, duration)
    """
    builder = InlineKeyboardBuilder()
    for service_id, name, price, duration in services:
        builder.row(
            InlineKeyboardButton(
                text=f"{name} - {price}₽ ({duration} мин)",
                callback_data=f"service:{service_id}"
            )
        )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="main_menu")
    )
    return builder.as_markup()


def get_photo_upload_kb() -> InlineKeyboardMarkup:
    """Keyboard for photo upload step."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="➡️ Продолжить без фото", callback_data="skip_photo")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_services")
    )
    return builder.as_markup()


def get_masters_kb(masters: List[tuple]) -> InlineKeyboardMarkup:
    """
    Keyboard with available masters.
    masters: List of tuples (master_id, full_name, specialization, rating)
    """
    builder = InlineKeyboardBuilder()
    for master_id, full_name, specialization, rating in masters:
        builder.row(
            InlineKeyboardButton(
                text=f"{full_name} - {specialization} ⭐{rating:.1f}",
                callback_data=f"master:{master_id}"
            )
        )
    builder.row(
        InlineKeyboardButton(text="👤 Любой мастер", callback_data="master:any")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_date")
    )
    return builder.as_markup()


def get_time_slots_kb(slots: List[str]) -> InlineKeyboardMarkup:
    """
    Keyboard with available time slots.
    slots: List of time strings (e.g., "10:00", "11:00")
    """
    builder = InlineKeyboardBuilder()
    # Show times in rows of 3
    for i in range(0, len(slots), 3):
        row_slots = slots[i:i+3]
        for slot in row_slots:
            builder.add(
                InlineKeyboardButton(text=slot, callback_data=f"time:{slot}")
            )
        builder.adjust(len(row_slots))
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_master")
    )
    return builder.as_markup()


def get_booking_confirmation_kb() -> InlineKeyboardMarkup:
    """Keyboard for booking confirmation."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✅ Подтвердить", callback_data="confirm_booking"),
        InlineKeyboardButton(text="✏️ Изменить", callback_data="edit_booking")
    )
    builder.row(
        InlineKeyboardButton(text="❌ Отменить", callback_data="cancel_booking")
    )
    return builder.as_markup()


def get_appointments_kb(appointments: List[tuple]) -> InlineKeyboardMarkup:
    """
    Keyboard with user's appointments.
    appointments: List of tuples (appointment_id, date, time, master_name, service_name)
    """
    builder = InlineKeyboardBuilder()
    for apt_id, apt_date, apt_time, master, service in appointments:
        builder.row(
            InlineKeyboardButton(
                text=f"{apt_date} {apt_time} - {master} ({service})",
                callback_data=f"view_apt:{apt_id}"
            )
        )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="main_menu")
    )
    return builder.as_markup()


def get_appointment_actions_kb(appointment_id: int) -> InlineKeyboardMarkup:
    """Keyboard with actions for a specific appointment."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📝 Изменить запись", callback_data=f"edit_apt:{appointment_id}"),
        InlineKeyboardButton(text="❌ Отменить запись", callback_data=f"cancel_apt:{appointment_id}")
    )
    builder.row(
        InlineKeyboardButton(text="📍 Как добраться", callback_data="show_location")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="my_appointments")
    )
    return builder.as_markup()


def get_cancel_confirmation_kb(appointment_id: int) -> InlineKeyboardMarkup:
    """Keyboard to confirm cancellation."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✅ Да, отменить", callback_data=f"confirm_cancel:{appointment_id}"),
        InlineKeyboardButton(text="❌ Нет", callback_data=f"view_apt:{appointment_id}")
    )
    return builder.as_markup()


def get_profile_kb() -> InlineKeyboardMarkup:
    """Keyboard for profile management."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✏️ Изменить имя", callback_data="edit_name"),
        InlineKeyboardButton(text="📱 Изменить телефон", callback_data="edit_phone")
    )
    builder.row(
        InlineKeyboardButton(text="🔔 Уведомления: ВКЛ", callback_data="toggle_notifications")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="main_menu")
    )
    return builder.as_markup()


def get_back_to_menu_kb() -> InlineKeyboardMarkup:
    """Simple back to main menu keyboard."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="main_menu")
    )
    return builder.as_markup()
