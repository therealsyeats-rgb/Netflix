"""
Text formatters for messages.
"""
from datetime import datetime, date, time
from database.models import Appointment, User, Master, Service, Review
from typing import Optional


def format_datetime(dt: datetime) -> str:
    """Format datetime to readable string."""
    return dt.strftime("%d.%m.%Y %H:%M")


def format_date(d: date) -> str:
    """Format date to readable string."""
    return d.strftime("%d.%m.%Y")


def format_time(t: time) -> str:
    """Format time to readable string."""
    return t.strftime("%H:%M")


def format_phone(phone: str) -> str:
    """Format phone number to readable format."""
    # Remove all non-digit characters
    import re
    digits = re.sub(r'\D', '', phone)

    # Format as +7 (XXX) XXX-XX-XX
    if len(digits) == 11 and digits[0] == '7':
        return f"+7 ({digits[1:4]}) {digits[4:7]}-{digits[7:9]}-{digits[9:11]}"
    elif len(digits) == 10:
        return f"+7 ({digits[0:3]}) {digits[3:6]}-{digits[6:8]}-{digits[8:10]}"
    return phone


def format_appointment_details(
    appointment: Appointment,
    include_client: bool = False,
    include_master: bool = True
) -> str:
    """
    Format appointment details as text.

    Args:
        appointment: Appointment object
        include_client: Whether to include client info
        include_master: Whether to include master info

    Returns:
        Formatted text
    """
    status_emoji = {
        'pending': '⏳',
        'confirmed': '✅',
        'completed': '✔️',
        'cancelled': '❌'
    }

    text = f"{status_emoji.get(appointment.status.value, '❓')} <b>Запись #{appointment.appointment_id}</b>\n\n"
    text += f"📅 <b>Дата:</b> {format_date(appointment.appointment_date)}\n"
    text += f"🕐 <b>Время:</b> {format_time(appointment.start_time)} - {format_time(appointment.end_time)}\n"

    if include_master and appointment.master:
        text += f"👤 <b>Мастер:</b> {appointment.master.user.full_name}\n"

    if include_client and appointment.client:
        text += f"👤 <b>Клиент:</b> {appointment.client.full_name}\n"
        text += f"📱 <b>Телефон:</b> {format_phone(appointment.client.phone_number)}\n"

    if appointment.service:
        text += f"💅 <b>Услуга:</b> {appointment.service.name}\n"
        text += f"💰 <b>Цена:</b> {appointment.service.base_price}₽\n"

    if appointment.description:
        text += f"\n📝 <b>Описание:</b>\n{appointment.description}\n"

    text += f"\n<b>Статус:</b> {get_status_text(appointment.status.value)}"

    if appointment.cancellation_reason:
        text += f"\n\n❌ <b>Причина отмены:</b> {appointment.cancellation_reason}"

    return text


def get_status_text(status: str) -> str:
    """Get readable status text."""
    status_map = {
        'pending': '⏳ Ожидает подтверждения',
        'confirmed': '✅ Подтверждена',
        'completed': '✔️ Завершена',
        'cancelled': '❌ Отменена'
    }
    return status_map.get(status, status)


def format_master_info(master: Master) -> str:
    """Format master information."""
    text = f"👤 <b>{master.user.full_name}</b>\n\n"
    text += f"💼 <b>Специализация:</b> {master.specialization}\n"
    text += f"⭐ <b>Рейтинг:</b> {master.rating:.1f}/5.0\n"

    if master.description:
        text += f"\n📝 <b>О мастере:</b>\n{master.description}\n"

    return text


def format_service_info(service: Service) -> str:
    """Format service information."""
    text = f"💅 <b>{service.name}</b>\n\n"

    if service.description:
        text += f"📝 {service.description}\n\n"

    text += f"⏱️ <b>Длительность:</b> {service.base_duration} минут\n"
    text += f"💰 <b>Цена:</b> {service.base_price}₽"

    return text


def format_review(review: Review) -> str:
    """Format review text."""
    stars = "⭐" * review.rating
    text = f"{stars} ({review.rating}/5)\n"

    if review.comment:
        text += f"\n💬 {review.comment}\n"

    text += f"\n<i>{format_datetime(review.created_at)}</i>"

    return text


def format_user_profile(user: User) -> str:
    """Format user profile information."""
    text = f"👤 <b>Профиль</b>\n\n"
    text += f"📛 <b>Имя:</b> {user.full_name}\n"
    text += f"📱 <b>Телефон:</b> {format_phone(user.phone_number)}\n"

    if user.telegram_username:
        text += f"🆔 <b>Username:</b> @{user.telegram_username}\n"

    text += f"📅 <b>Регистрация:</b> {format_datetime(user.registration_date)}\n"

    return text
