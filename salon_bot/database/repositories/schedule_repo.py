"""
Repository for WorkSchedule and TimeSlot operations.
"""
from sqlalchemy import select, delete, and_
from sqlalchemy.ext.asyncio import AsyncSession
from database.models import WorkSchedule, TimeSlot, MasterDayOff
from datetime import date, time
from typing import Optional, List


class ScheduleRepository:
    """Repository for managing work schedules and time slots."""

    def __init__(self, session: AsyncSession):
        self.session = session

    # Work Schedule operations
    async def create_work_schedule(
        self,
        master_id: int,
        day_of_week: int,
        start_time: time,
        end_time: time,
        is_working: bool = True,
        slot_duration: int = 60
    ) -> WorkSchedule:
        """Create a work schedule entry."""
        schedule = WorkSchedule(
            master_id=master_id,
            day_of_week=day_of_week,
            start_time=start_time,
            end_time=end_time,
            is_working=is_working,
            slot_duration=slot_duration
        )
        self.session.add(schedule)
        await self.session.commit()
        await self.session.refresh(schedule)
        return schedule

    async def get_master_schedule(self, master_id: int) -> List[WorkSchedule]:
        """Get all schedule entries for a master."""
        result = await self.session.execute(
            select(WorkSchedule)
            .where(WorkSchedule.master_id == master_id)
            .order_by(WorkSchedule.day_of_week)
        )
        return list(result.scalars().all())

    async def get_schedule_for_day(
        self,
        master_id: int,
        day_of_week: int
    ) -> Optional[WorkSchedule]:
        """Get schedule for specific day of week."""
        result = await self.session.execute(
            select(WorkSchedule).where(
                and_(
                    WorkSchedule.master_id == master_id,
                    WorkSchedule.day_of_week == day_of_week
                )
            )
        )
        return result.scalar_one_or_none()

    async def update_schedule(
        self,
        schedule_id: int,
        **kwargs
    ) -> Optional[WorkSchedule]:
        """Update schedule entry."""
        schedule = await self.session.get(WorkSchedule, schedule_id)
        if schedule:
            for key, value in kwargs.items():
                setattr(schedule, key, value)
            await self.session.commit()
            await self.session.refresh(schedule)
        return schedule

    async def delete_schedule(self, schedule_id: int) -> bool:
        """Delete a schedule entry."""
        await self.session.execute(
            delete(WorkSchedule).where(WorkSchedule.schedule_id == schedule_id)
        )
        await self.session.commit()
        return True

    async def delete_master_schedule(self, master_id: int) -> bool:
        """Delete all schedule entries for a master."""
        await self.session.execute(
            delete(WorkSchedule).where(WorkSchedule.master_id == master_id)
        )
        await self.session.commit()
        return True

    # Time Slot operations
    async def create_time_slot(
        self,
        master_id: int,
        slot_date: date,
        start_time: time,
        end_time: time,
        is_available: bool = True
    ) -> TimeSlot:
        """Create a time slot."""
        slot = TimeSlot(
            master_id=master_id,
            date=slot_date,
            start_time=start_time,
            end_time=end_time,
            is_available=is_available
        )
        self.session.add(slot)
        await self.session.commit()
        await self.session.refresh(slot)
        return slot

    async def get_available_slots(
        self,
        master_id: int,
        slot_date: date
    ) -> List[TimeSlot]:
        """Get all available time slots for a master on a specific date."""
        result = await self.session.execute(
            select(TimeSlot).where(
                and_(
                    TimeSlot.master_id == master_id,
                    TimeSlot.date == slot_date,
                    TimeSlot.is_available == True
                )
            ).order_by(TimeSlot.start_time)
        )
        return list(result.scalars().all())

    async def get_slot(
        self,
        master_id: int,
        slot_date: date,
        start_time: time
    ) -> Optional[TimeSlot]:
        """Get a specific time slot."""
        result = await self.session.execute(
            select(TimeSlot).where(
                and_(
                    TimeSlot.master_id == master_id,
                    TimeSlot.date == slot_date,
                    TimeSlot.start_time == start_time
                )
            )
        )
        return result.scalar_one_or_none()

    async def book_slot(
        self,
        master_id: int,
        slot_date: date,
        start_time: time
    ) -> bool:
        """Mark a time slot as unavailable (booked)."""
        slot = await self.get_slot(master_id, slot_date, start_time)
        if slot:
            slot.is_available = False
            await self.session.commit()
            return True
        return False

    async def free_slot(
        self,
        master_id: int,
        slot_date: date,
        start_time: time
    ) -> bool:
        """Mark a time slot as available (free)."""
        slot = await self.get_slot(master_id, slot_date, start_time)
        if slot:
            slot.is_available = True
            await self.session.commit()
            return True
        return False

    async def delete_old_slots(self, before_date: date) -> int:
        """Delete time slots before a certain date."""
        result = await self.session.execute(
            delete(TimeSlot).where(TimeSlot.date < before_date)
        )
        await self.session.commit()
        return result.rowcount

    # Master Days Off operations
    async def add_day_off(
        self,
        master_id: int,
        day_off_date: date,
        reason: Optional[str] = None
    ) -> MasterDayOff:
        """Add a day off for master."""
        day_off = MasterDayOff(
            master_id=master_id,
            date=day_off_date,
            reason=reason
        )
        self.session.add(day_off)
        await self.session.commit()
        await self.session.refresh(day_off)
        return day_off

    async def get_days_off(
        self,
        master_id: int,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None
    ) -> List[MasterDayOff]:
        """Get master's days off."""
        query = select(MasterDayOff).where(MasterDayOff.master_id == master_id)

        if start_date:
            query = query.where(MasterDayOff.date >= start_date)
        if end_date:
            query = query.where(MasterDayOff.date <= end_date)

        query = query.order_by(MasterDayOff.date)

        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def is_day_off(self, master_id: int, check_date: date) -> bool:
        """Check if a specific date is a day off for master."""
        result = await self.session.execute(
            select(MasterDayOff).where(
                and_(
                    MasterDayOff.master_id == master_id,
                    MasterDayOff.date == check_date
                )
            )
        )
        return result.scalar_one_or_none() is not None

    async def remove_day_off(self, day_off_id: int) -> bool:
        """Remove a day off."""
        await self.session.execute(
            delete(MasterDayOff).where(MasterDayOff.day_off_id == day_off_id)
        )
        await self.session.commit()
        return True
