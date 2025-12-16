"""
Keyboards for admin interface.
"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from typing import List


def get_admin_main_menu_kb() -> ReplyKeyboardMarkup:
    """Main menu keyboard for administrators."""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="👥 Управление мастерами")
    )
    builder.row(
        KeyboardButton(text="📊 Статистика салона"),
        KeyboardButton(text="📋 Все записи")
    )
    builder.row(
        KeyboardButton(text="💰 Финансы"),
        KeyboardButton(text="⚙️ Настройки салона")
    )
    builder.row(
        KeyboardButton(text="📢 Рассылка"),
        KeyboardButton(text="🚫 Черный список")
    )
    return builder.as_markup(resize_keyboard=True)


def get_masters_management_kb() -> InlineKeyboardMarkup:
    """Keyboard for masters management menu."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="➕ Добавить мастера", callback_data="add_master")
    )
    builder.row(
        InlineKeyboardButton(text="📋 Список мастеров", callback_data="list_masters")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="admin_menu")
    )
    return builder.as_markup()


def get_masters_list_kb(masters: List[tuple]) -> InlineKeyboardMarkup:
    """
    Keyboard with list of masters.
    masters: List of tuples (master_id, full_name, specialization, is_active, rating)
    """
    builder = InlineKeyboardBuilder()
    for master_id, name, spec, active, rating in masters:
        status = "✅" if active else "🚫"
        builder.row(
            InlineKeyboardButton(
                text=f"{status} {name} - {spec} ⭐{rating:.1f}",
                callback_data=f"admin_master:{master_id}"
            )
        )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="masters_management")
    )
    return builder.as_markup()


def get_master_actions_kb(master_id: int, is_active: bool) -> InlineKeyboardMarkup:
    """Keyboard with actions for a specific master."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✏️ Редактировать", callback_data=f"edit_master:{master_id}")
    )
    builder.row(
        InlineKeyboardButton(text="📅 Просмотреть график", callback_data=f"view_schedule:{master_id}")
    )
    builder.row(
        InlineKeyboardButton(text="📋 Записи мастера", callback_data=f"master_apts:{master_id}")
    )

    if is_active:
        builder.row(
            InlineKeyboardButton(text="🚫 Деактивировать", callback_data=f"deactivate:{master_id}")
        )
    else:
        builder.row(
            InlineKeyboardButton(text="✅ Активировать", callback_data=f"activate:{master_id}")
        )

    builder.row(
        InlineKeyboardButton(text="🗑 Удалить", callback_data=f"delete_master:{master_id}")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="list_masters")
    )
    return builder.as_markup()


def get_delete_confirmation_kb(master_id: int) -> InlineKeyboardMarkup:
    """Keyboard to confirm master deletion."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✅ Да, удалить", callback_data=f"confirm_delete:{master_id}"),
        InlineKeyboardButton(text="❌ Отмена", callback_data=f"admin_master:{master_id}")
    )
    return builder.as_markup()


def get_appointments_filters_kb() -> InlineKeyboardMarkup:
    """Keyboard with filters for appointments."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📅 Сегодня", callback_data="admin_apts:today"),
        InlineKeyboardButton(text="📆 Неделя", callback_data="admin_apts:week")
    )
    builder.row(
        InlineKeyboardButton(text="📊 Месяц", callback_data="admin_apts:month"),
        InlineKeyboardButton(text="📋 Все", callback_data="admin_apts:all")
    )
    builder.row(
        InlineKeyboardButton(text="⏳ Ожидают", callback_data="admin_apts:pending"),
        InlineKeyboardButton(text="✅ Подтверждены", callback_data="admin_apts:confirmed")
    )
    builder.row(
        InlineKeyboardButton(text="✔️ Завершены", callback_data="admin_apts:completed"),
        InlineKeyboardButton(text="❌ Отменены", callback_data="admin_apts:cancelled")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="admin_menu")
    )
    return builder.as_markup()


def get_services_management_kb() -> InlineKeyboardMarkup:
    """Keyboard for services management."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="➕ Добавить услугу", callback_data="add_service")
    )
    builder.row(
        InlineKeyboardButton(text="📋 Список услуг", callback_data="list_services")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="admin_menu")
    )
    return builder.as_markup()


def get_services_list_kb(services: List[tuple]) -> InlineKeyboardMarkup:
    """
    Keyboard with list of services.
    services: List of tuples (service_id, name, price, duration, is_active)
    """
    builder = InlineKeyboardBuilder()
    for service_id, name, price, duration, active in services:
        status = "✅" if active else "🚫"
        builder.row(
            InlineKeyboardButton(
                text=f"{status} {name} - {price}₽ ({duration} мин)",
                callback_data=f"admin_service:{service_id}"
            )
        )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="settings_menu")
    )
    return builder.as_markup()


def get_service_actions_kb(service_id: int, is_active: bool) -> InlineKeyboardMarkup:
    """Keyboard with actions for a specific service."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✏️ Редактировать", callback_data=f"edit_service:{service_id}")
    )

    if is_active:
        builder.row(
            InlineKeyboardButton(text="🚫 Деактивировать", callback_data=f"deactivate_service:{service_id}")
        )
    else:
        builder.row(
            InlineKeyboardButton(text="✅ Активировать", callback_data=f"activate_service:{service_id}")
        )

    builder.row(
        InlineKeyboardButton(text="🗑 Удалить", callback_data=f"delete_service:{service_id}")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="list_services")
    )
    return builder.as_markup()


def get_broadcast_audience_kb() -> InlineKeyboardMarkup:
    """Keyboard to select broadcast audience."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="👥 Все клиенты", callback_data="broadcast:all_clients")
    )
    builder.row(
        InlineKeyboardButton(text="😴 Не записывались 30+ дней", callback_data="broadcast:inactive_30")
    )
    builder.row(
        InlineKeyboardButton(text="😴 Не записывались 60+ дней", callback_data="broadcast:inactive_60")
    )
    builder.row(
        InlineKeyboardButton(text="⭐ Постоянные клиенты", callback_data="broadcast:regulars")
    )
    builder.row(
        InlineKeyboardButton(text="◀️ Назад", callback_data="admin_menu")
    )
    return builder.as_markup()


def get_broadcast_confirm_kb() -> InlineKeyboardMarkup:
    """Keyboard to confirm broadcast."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📤 Отправить сейчас", callback_data="send_broadcast:now")
    )
    builder.row(
        InlineKeyboardButton(text="⏰ Запланировать", callback_data="send_broadcast:schedule")
    )
    builder.row(
        InlineKeyboardButton(text="❌ Отмена", callback_data="admin_menu")
    )
    return builder.as_markup()


def get_stats_kb() -> InlineKeyboardMarkup:
    """Keyboard for statistics menu."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📊 Общая статистика", callback_data="stats:general")
    )
    builder.row(
        InlineKeyboardButton(text="💰 Финансы", callback_data="stats:finance")
    )
    builder.row(
        InlineKeyboardButton(text="👥 Популярные мастера", callback_data="stats:masters")
    )
    builder.row(
        InlineKeyboardButton(text="💅 Популярные услуги", callback_data="stats:services")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="admin_menu")
    )
    return builder.as_markup()


def get_settings_kb() -> InlineKeyboardMarkup:
    """Keyboard for salon settings."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="ℹ️ Основная информация", callback_data="settings:info")
    )
    builder.row(
        InlineKeyboardButton(text="💅 Управление услугами", callback_data="settings:services")
    )
    builder.row(
        InlineKeyboardButton(text="⚙️ Настройки записи", callback_data="settings:booking")
    )
    builder.row(
        InlineKeyboardButton(text="📝 Шаблоны сообщений", callback_data="settings:templates")
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="admin_menu")
    )
    return builder.as_markup()


def get_blacklist_kb(users: List[tuple]) -> InlineKeyboardMarkup:
    """
    Keyboard with blacklisted users.
    users: List of tuples (user_id, full_name, phone_number)
    """
    builder = InlineKeyboardBuilder()
    for user_id, name, phone in users:
        builder.row(
            InlineKeyboardButton(
                text=f"🚫 {name} ({phone})",
                callback_data=f"unblock:{user_id}"
            )
        )
    builder.row(
        InlineKeyboardButton(text="🏠 Главное меню", callback_data="admin_menu")
    )
    return builder.as_markup()
