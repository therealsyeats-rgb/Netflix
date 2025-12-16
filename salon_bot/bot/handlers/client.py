"""
Client handlers - booking appointments and profile management.
This is a basic implementation. Full implementation would include all booking flow.
"""
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession
from database.repositories import AppointmentRepository
from database.models import User, AppointmentStatus
from bot.filters.role import IsClient
from bot.keyboards.client_kb import get_appointments_kb, get_back_to_menu_kb
from bot.utils.formatters import format_appointment_details, format_date, format_time
import logging

logger = logging.getLogger(__name__)

router = Router()
router.message.filter(IsClient())
router.callback_query.filter(IsClient())


@router.message(F.text == "📋 Мои записи")
async def my_appointments(
    message: Message,
    user: User,
    session: AsyncSession
):
    """Show user's appointments."""
    apt_repo = AppointmentRepository(session)

    # Get future appointments
    appointments = await apt_repo.get_client_appointments(
        client_id=user.user_id,
        future_only=True
    )

    if not appointments:
        await message.answer(
            "У вас пока нет активных записей.\n\n"
            "Вы можете записаться, выбрав соответствующий пункт в меню.",
            reply_markup=get_back_to_menu_kb()
        )
        return

    # Format appointments for keyboard
    apt_list = []
    for apt in appointments:
        apt_list.append((
            apt.appointment_id,
            format_date(apt.appointment_date),
            format_time(apt.start_time),
            apt.master.user.full_name,
            apt.service.name
        ))

    text = "📋 <b>Ваши записи:</b>\n\nВыберите запись для просмотра деталей:"

    await message.answer(
        text,
        parse_mode="HTML",
        reply_markup=get_appointments_kb(apt_list)
    )


@router.callback_query(F.data.startswith("view_apt:"))
async def view_appointment_details(
    callback: CallbackQuery,
    session: AsyncSession
):
    """Show appointment details."""
    appointment_id = int(callback.data.split(":")[1])

    apt_repo = AppointmentRepository(session)
    appointment = await apt_repo.get_appointment(appointment_id)

    if not appointment:
        await callback.answer("Запись не найдена", show_alert=True)
        return

    # Format appointment details
    details = format_appointment_details(appointment, include_master=True)

    from bot.keyboards.client_kb import get_appointment_actions_kb

    await callback.message.edit_text(
        details,
        parse_mode="HTML",
        reply_markup=get_appointment_actions_kb(appointment_id)
    )
    await callback.answer()


@router.message(F.text == "⏰ История посещений")
async def appointment_history(
    message: Message,
    user: User,
    session: AsyncSession
):
    """Show completed appointments."""
    apt_repo = AppointmentRepository(session)

    # Get completed appointments
    appointments = await apt_repo.get_client_appointments(
        client_id=user.user_id,
        status=AppointmentStatus.COMPLETED
    )

    if not appointments:
        await message.answer(
            "У вас пока нет завершенных записей.",
            reply_markup=get_back_to_menu_kb()
        )
        return

    text = "⏰ <b>История посещений:</b>\n\n"

    for apt in appointments[:10]:  # Show last 10
        text += f"📅 {format_date(apt.appointment_date)} - {apt.service.name}\n"
        text += f"👤 Мастер: {apt.master.user.full_name}\n\n"

    await message.answer(
        text,
        parse_mode="HTML",
        reply_markup=get_back_to_menu_kb()
    )


@router.message(F.text == "👤 Мой профиль")
async def my_profile(message: Message, user: User):
    """Show user profile."""
    from bot.utils.formatters import format_user_profile
    from bot.keyboards.client_kb import get_profile_kb

    profile_text = format_user_profile(user)

    await message.answer(
        profile_text,
        parse_mode="HTML",
        reply_markup=get_profile_kb()
    )


@router.message(F.text == "📅 Записаться на процедуру")
async def start_booking(message: Message):
    """Start booking process."""
    # This would start the booking flow with FSM
    # For brevity, showing a placeholder
    await message.answer(
        "📅 <b>Запись на процедуру</b>\n\n"
        "Функционал записи находится в разработке.\n\n"
        "Полная реализация включает:\n"
        "1. Выбор услуги\n"
        "2. Выбор даты\n"
        "3. Выбор мастера\n"
        "4. Выбор времени\n"
        "5. Подтверждение записи\n\n"
        "Для реализации требуется создать полный flow с FSM.",
        parse_mode="HTML",
        reply_markup=get_back_to_menu_kb()
    )
