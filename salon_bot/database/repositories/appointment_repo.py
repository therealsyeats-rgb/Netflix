"""
Repository for Appointment operations.
"""
from sqlalchemy import select, update, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from database.models import Appointment, AppointmentStatus, User, Master, Service
from datetime import date, time, datetime
from typing import Optional, List


class AppointmentRepository:
    """Repository for managing appointments."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_appointment(
        self,
        client_id: int,
        master_id: int,
        service_id: int,
        appointment_date: date,
        start_time: time,
        end_time: time,
        description: Optional[str] = None,
        photo_url: Optional[str] = None
    ) -> Appointment:
        """Create a new appointment."""
        appointment = Appointment(
            client_id=client_id,
            master_id=master_id,
            service_id=service_id,
            appointment_date=appointment_date,
            start_time=start_time,
            end_time=end_time,
            description=description,
            photo_url=photo_url,
            status=AppointmentStatus.PENDING
        )
        self.session.add(appointment)
        await self.session.commit()
        await self.session.refresh(appointment)
        return appointment

    async def get_appointment(self, appointment_id: int) -> Optional[Appointment]:
        """Get appointment by ID with related data."""
        result = await self.session.execute(
            select(Appointment)
            .options(
                selectinload(Appointment.client),
                selectinload(Appointment.master),
                selectinload(Appointment.service)
            )
            .where(Appointment.appointment_id == appointment_id)
        )
        return result.scalar_one_or_none()

    async def get_client_appointments(
        self,
        client_id: int,
        status: Optional[AppointmentStatus] = None,
        future_only: bool = False
    ) -> List[Appointment]:
        """Get all appointments for a client."""
        query = select(Appointment).options(
            selectinload(Appointment.master),
            selectinload(Appointment.service)
        ).where(Appointment.client_id == client_id)

        if status:
            query = query.where(Appointment.status == status)

        if future_only:
            today = date.today()
            query = query.where(Appointment.appointment_date >= today)

        query = query.order_by(Appointment.appointment_date, Appointment.start_time)

        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def get_master_appointments(
        self,
        master_id: int,
        appointment_date: Optional[date] = None,
        status: Optional[AppointmentStatus] = None
    ) -> List[Appointment]:
        """Get all appointments for a master."""
        query = select(Appointment).options(
            selectinload(Appointment.client),
            selectinload(Appointment.service)
        ).where(Appointment.master_id == master_id)

        if appointment_date:
            query = query.where(Appointment.appointment_date == appointment_date)

        if status:
            query = query.where(Appointment.status == status)

        query = query.order_by(Appointment.appointment_date, Appointment.start_time)

        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def get_all_appointments(
        self,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        status: Optional[AppointmentStatus] = None
    ) -> List[Appointment]:
        """Get all appointments with optional filters."""
        query = select(Appointment).options(
            selectinload(Appointment.client),
            selectinload(Appointment.master),
            selectinload(Appointment.service)
        )

        if start_date and end_date:
            query = query.where(
                and_(
                    Appointment.appointment_date >= start_date,
                    Appointment.appointment_date <= end_date
                )
            )
        elif start_date:
            query = query.where(Appointment.appointment_date >= start_date)

        if status:
            query = query.where(Appointment.status == status)

        query = query.order_by(Appointment.appointment_date.desc(), Appointment.start_time)

        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def update_appointment(
        self,
        appointment_id: int,
        **kwargs
    ) -> Optional[Appointment]:
        """Update appointment fields."""
        kwargs['updated_at'] = datetime.utcnow()
        await self.session.execute(
            update(Appointment)
            .where(Appointment.appointment_id == appointment_id)
            .values(**kwargs)
        )
        await self.session.commit()
        return await self.get_appointment(appointment_id)

    async def cancel_appointment(
        self,
        appointment_id: int,
        reason: Optional[str] = None
    ) -> Optional[Appointment]:
        """Cancel an appointment."""
        return await self.update_appointment(
            appointment_id,
            status=AppointmentStatus.CANCELLED,
            cancellation_reason=reason
        )

    async def confirm_appointment(self, appointment_id: int) -> Optional[Appointment]:
        """Confirm an appointment."""
        return await self.update_appointment(
            appointment_id,
            status=AppointmentStatus.CONFIRMED
        )

    async def complete_appointment(self, appointment_id: int) -> Optional[Appointment]:
        """Mark appointment as completed."""
        return await self.update_appointment(
            appointment_id,
            status=AppointmentStatus.COMPLETED
        )

    async def check_time_conflict(
        self,
        master_id: int,
        appointment_date: date,
        start_time: time,
        end_time: time,
        exclude_appointment_id: Optional[int] = None
    ) -> bool:
        """Check if there's a time conflict for the master."""
        query = select(Appointment).where(
            and_(
                Appointment.master_id == master_id,
                Appointment.appointment_date == appointment_date,
                Appointment.status.in_([AppointmentStatus.PENDING, AppointmentStatus.CONFIRMED]),
                or_(
                    and_(
                        Appointment.start_time <= start_time,
                        Appointment.end_time > start_time
                    ),
                    and_(
                        Appointment.start_time < end_time,
                        Appointment.end_time >= end_time
                    ),
                    and_(
                        Appointment.start_time >= start_time,
                        Appointment.end_time <= end_time
                    )
                )
            )
        )

        if exclude_appointment_id:
            query = query.where(Appointment.appointment_id != exclude_appointment_id)

        result = await self.session.execute(query)
        conflicting = result.scalar_one_or_none()
        return conflicting is not None

    async def get_appointments_count(
        self,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        status: Optional[AppointmentStatus] = None
    ) -> int:
        """Get count of appointments with filters."""
        query = select(Appointment)

        if start_date and end_date:
            query = query.where(
                and_(
                    Appointment.appointment_date >= start_date,
                    Appointment.appointment_date <= end_date
                )
            )

        if status:
            query = query.where(Appointment.status == status)

        result = await self.session.execute(query)
        return len(list(result.scalars().all()))
