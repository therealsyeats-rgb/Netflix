"""
Registration handler for new users.
"""
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession
from database.repositories import UserRepository
from database.models import UserRole
from bot.states.client_states import RegistrationStates
from bot.keyboards.client_kb import get_phone_request_kb, get_consent_kb, get_main_menu_kb
from bot.utils.validators import validate_name
import logging

logger = logging.getLogger(__name__)

router = Router()


async def start_registration(message: Message, state: FSMContext):
    """Start registration process."""
    welcome_text = (
        "👋 Добро пожаловать в наш салон красоты!\n\n"
        "Для начала работы нам нужна небольшая информация.\n\n"
        "📝 Пожалуйста, введите ваше имя и фамилию:"
    )

    await message.answer(welcome_text)
    await state.set_state(RegistrationStates.waiting_for_name)


@router.message(RegistrationStates.waiting_for_name)
async def process_name(message: Message, state: FSMContext):
    """Process user name input."""
    name = message.text.strip()

    # Validate name
    is_valid, error = validate_name(name)
    if not is_valid:
        await message.answer(f"❌ {error}\n\nПожалуйста, введите корректное имя:")
        return

    # Save name to state
    await state.update_data(full_name=name)

    # Request phone number
    await message.answer(
        "📱 Теперь поделитесь своим номером телефона.\n\n"
        "Нажмите на кнопку ниже:",
        reply_markup=get_phone_request_kb()
    )
    await state.set_state(RegistrationStates.waiting_for_phone)


@router.message(RegistrationStates.waiting_for_phone, F.contact)
async def process_phone_contact(message: Message, state: FSMContext):
    """Process phone number from contact."""
    phone_number = message.contact.phone_number

    # Save phone to state
    await state.update_data(phone_number=phone_number)

    # Ask for consent
    consent_text = (
        "📋 <b>Согласие на обработку персональных данных</b>\n\n"
        "Регистрируясь в боте, вы соглашаетесь на обработку ваших "
        "персональных данных (имя, номер телефона) для целей записи "
        "на услуги салона.\n\n"
        "Даёте ли вы согласие?"
    )

    await message.answer(
        consent_text,
        parse_mode="HTML",
        reply_markup=get_consent_kb()
    )
    await state.set_state(RegistrationStates.waiting_for_consent)


@router.callback_query(RegistrationStates.waiting_for_consent, F.data == "consent_yes")
async def process_consent_yes(
    callback: CallbackQuery,
    state: FSMContext,
    session: AsyncSession
):
    """Process consent confirmation."""
    # Get data from state
    data = await state.get_data()
    full_name = data.get('full_name')
    phone_number = data.get('phone_number')

    # Create user in database
    user_repo = UserRepository(session)
    try:
        user = await user_repo.create_user(
            user_id=callback.from_user.id,
            full_name=full_name,
            phone_number=phone_number,
            telegram_username=callback.from_user.username,
            role=UserRole.CLIENT
        )

        await callback.message.delete()
        await callback.message.answer(
            f"✅ Регистрация завершена!\n\n"
            f"Добро пожаловать, {full_name}! 🎉\n\n"
            f"Вы можете записаться на процедуру, выбрав соответствующий "
            f"пункт в меню.",
            reply_markup=get_main_menu_kb()
        )

        await state.clear()
        logger.info(f"New user registered: {user.user_id} - {user.full_name}")

    except Exception as e:
        logger.error(f"Error creating user: {e}")
        await callback.message.answer(
            "❌ Произошла ошибка при регистрации. Попробуйте позже."
        )

    await callback.answer()


@router.callback_query(RegistrationStates.waiting_for_consent, F.data == "consent_no")
async def process_consent_no(callback: CallbackQuery, state: FSMContext):
    """Process consent rejection."""
    await callback.message.delete()
    await callback.message.answer(
        "❌ Без согласия на обработку данных регистрация невозможна.\n\n"
        "Если передумаете, используйте команду /start"
    )
    await state.clear()
    await callback.answer()
