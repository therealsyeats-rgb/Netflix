"""
FSM States for client flows.
"""
from aiogram.fsm.state import State, StatesGroup


class RegistrationStates(StatesGroup):
    """States for client registration process."""
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_consent = State()


class BookingStates(StatesGroup):
    """States for appointment booking process."""
    selecting_service = State()
    entering_description = State()
    uploading_photo = State()
    selecting_date = State()
    selecting_master = State()
    selecting_time = State()
    confirming_appointment = State()


class ProfileStates(StatesGroup):
    """States for profile editing."""
    editing_name = State()
    editing_phone = State()


class ReviewStates(StatesGroup):
    """States for leaving a review."""
    selecting_appointment = State()
    entering_rating = State()
    entering_comment = State()
