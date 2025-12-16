"""
Common handlers for all users.
"""
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from database.models import User
from bot.keyboards.client_kb import get_main_menu_kb
from bot.keyboards.master_kb import get_master_main_menu_kb
from bot.keyboards.admin_kb import get_admin_main_menu_kb
from bot.config import settings
import logging

logger = logging.getLogger(__name__)

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, user: User | None):
    """Handle /start command."""
    if user is None:
        # User not registered - start registration
        from bot.handlers.registration import start_registration
        await start_registration(message)
        return

    # User already registered - show appropriate menu
    greeting = f"👋 Здравствуйте, {user.full_name}!\n\n"

    if user.role.value == "client":
        greeting += "Добро пожаловать в наш салон красоты! 💅\nВыберите действие:"
        await message.answer(greeting, reply_markup=get_main_menu_kb())

    elif user.role.value == "master":
        greeting += "Добро пожаловать в кабинет мастера! 💼"
        await message.answer(greeting, reply_markup=get_master_main_menu_kb())

    elif user.role.value == "admin":
        greeting += "Добро пожаловать в панель администратора! ⚙️"
        await message.answer(greeting, reply_markup=get_admin_main_menu_kb())


@router.message(Command("help"))
async def cmd_help(message: Message, user: User | None):
    """Handle /help command."""
    help_text = (
        "🤖 <b>Справка по боту</b>\n\n"
        "Этот бот предназначен для записи в салон красоты.\n\n"
        "<b>Доступные команды:</b>\n"
        "/start - Главное меню\n"
        "/help - Справка\n"
        "/cancel - Отменить текущее действие\n\n"
    )

    if user and user.role.value == "client":
        help_text += (
            "<b>Возможности клиента:</b>\n"
            "• Запись на процедуру\n"
            "• Просмотр своих записей\n"
            "• История посещений\n"
            "• Оставить отзыв\n"
            "• Редактирование профиля\n"
        )
    elif user and user.role.value == "master":
        help_text += (
            "<b>Возможности мастера:</b>\n"
            "• Просмотр записей\n"
            "• Управление графиком\n"
            "• Статистика\n"
            "• Просмотр отзывов\n"
        )
    elif user and user.role.value == "admin":
        help_text += (
            "<b>Возможности администратора:</b>\n"
            "• Управление мастерами\n"
            "• Статистика салона\n"
            "• Управление записями\n"
            "• Настройки салона\n"
            "• Рассылка сообщений\n"
        )

    help_text += f"\n\n📞 По вопросам обращайтесь: {settings.SALON_PHONE}"

    await message.answer(help_text, parse_mode="HTML")


@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext):
    """Handle /cancel command."""
    current_state = await state.get_state()

    if current_state is None:
        await message.answer("Нечего отменять.")
        return

    await state.clear()
    await message.answer(
        "✅ Действие отменено.\n\nВыберите действие из меню.",
        reply_markup=get_main_menu_kb()
    )


@router.message(F.text == "🏠 Главное меню")
async def back_to_main_menu(message: Message, user: User | None, state: FSMContext):
    """Return to main menu."""
    await state.clear()

    if user is None:
        await message.answer("Пожалуйста, зарегистрируйтесь: /start")
        return

    if user.role.value == "client":
        await message.answer(
            "Главное меню:",
            reply_markup=get_main_menu_kb()
        )
    elif user.role.value == "master":
        await message.answer(
            "Главное меню мастера:",
            reply_markup=get_master_main_menu_kb()
        )
    elif user.role.value == "admin":
        await message.answer(
            "Главное меню администратора:",
            reply_markup=get_admin_main_menu_kb()
        )


@router.message(F.text == "📞 Контакты")
async def show_contacts(message: Message):
    """Show salon contacts."""
    contacts_text = (
        f"📍 <b>{settings.SALON_NAME}</b>\n\n"
        f"📌 <b>Адрес:</b>\n{settings.SALON_ADDRESS}\n\n"
        f"📞 <b>Телефон:</b>\n{settings.SALON_PHONE}\n\n"
        f"⏰ <b>Режим работы:</b>\nПн-Сб: 9:00 - 20:00\nВс: 10:00 - 18:00"
    )

    await message.answer(contacts_text, parse_mode="HTML")


@router.message(F.text == "ℹ️ О салоне")
async def show_about(message: Message):
    """Show information about salon."""
    about_text = (
        f"💅 <b>{settings.SALON_NAME}</b>\n\n"
        "Мы - современный салон красоты с профессиональными мастерами "
        "и качественными материалами.\n\n"
        "<b>Наши услуги:</b>\n"
        "• Маникюр\n"
        "• Педикюр\n"
        "• Наращивание ногтей\n"
        "• Покрытие гель-лаком\n"
        "• Укрепление ногтей\n"
        "• Дизайн ногтей\n\n"
        "Запишитесь к нам и убедитесь в качестве наших услуг! ✨"
    )

    await message.answer(about_text, parse_mode="HTML")
