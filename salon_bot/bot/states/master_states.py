"""
FSM States for master flows.
"""
from aiogram.fsm.state import State, StatesGroup


class ScheduleStates(StatesGroup):
    """States for schedule management."""
    selecting_day = State()
    setting_start_time = State()
    setting_end_time = State()
    setting_working_status = State()
    setting_slot_duration = State()
    confirming_schedule = State()


class DayOffStates(StatesGroup):
    """States for adding days off."""
    selecting_date = State()
    entering_reason = State()
    confirming_day_off = State()


class AppointmentManagementStates(StatesGroup):
    """States for managing appointments."""
    viewing_appointment = State()
    entering_cancellation_reason = State()
    suggesting_new_time = State()


class ProfileUpdateStates(StatesGroup):
    """States for updating master profile."""
    editing_specialization = State()
    editing_description = State()
    uploading_photo = State()
    confirming_changes = State()
