"""
FSM States for admin flows.
"""
from aiogram.fsm.state import State, StatesGroup


class MasterManagementStates(StatesGroup):
    """States for managing masters."""
    entering_user_id = State()
    entering_name = State()
    entering_specialization = State()
    entering_description = State()
    uploading_photo = State()
    confirming_master = State()


class ServiceManagementStates(StatesGroup):
    """States for managing services."""
    entering_service_name = State()
    entering_description = State()
    entering_duration = State()
    entering_price = State()
    confirming_service = State()
    editing_service = State()


class BroadcastStates(StatesGroup):
    """States for sending broadcasts."""
    selecting_audience = State()
    entering_message = State()
    uploading_photo = State()
    scheduling_broadcast = State()
    confirming_broadcast = State()


class SettingsStates(StatesGroup):
    """States for salon settings management."""
    editing_salon_name = State()
    editing_address = State()
    editing_phone = State()
    editing_working_hours = State()
    editing_booking_settings = State()
