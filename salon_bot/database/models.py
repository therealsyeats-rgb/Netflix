"""
Database models for the salon booking bot.
Using SQLAlchemy 2.0 async style.
"""
from datetime import datetime, date, time
from typing import List
from sqlalchemy import (
    BigInteger, String, Boolean, DateTime, Date, Time,
    Integer, Float, Text, Enum, ForeignKey, Index
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
import enum


class Base(DeclarativeBase):
    """Base class for all models."""
    pass


class UserRole(str, enum.Enum):
    """User role enumeration."""
    CLIENT = "client"
    MASTER = "master"
    ADMIN = "admin"


class AppointmentStatus(str, enum.Enum):
    """Appointment status enumeration."""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class NotificationType(str, enum.Enum):
    """Notification type enumeration."""
    REMINDER = "reminder"
    CONFIRMATION = "confirmation"
    CANCELLATION = "cancellation"
    NEW_APPOINTMENT = "new_appointment"


class User(Base):
    """User model - stores all users (clients, masters, admins)."""
    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.CLIENT)
    full_name: Mapped[str] = mapped_column(String(255))
    phone_number: Mapped[str] = mapped_column(String(20))
    telegram_username: Mapped[str | None] = mapped_column(String(100), nullable=True)
    registration_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    is_blocked: Mapped[bool] = mapped_column(Boolean, default=False)
    notifications_enabled: Mapped[bool] = mapped_column(Boolean, default=True)

    # Relationships
    master_profile: Mapped["Master"] = relationship(back_populates="user", uselist=False)
    client_appointments: Mapped[List["Appointment"]] = relationship(
        back_populates="client", foreign_keys="Appointment.client_id"
    )
    client_reviews: Mapped[List["Review"]] = relationship(
        back_populates="client", foreign_keys="Review.client_id"
    )
    notifications: Mapped[List["Notification"]] = relationship(back_populates="user")
    bonuses: Mapped["ClientBonus"] = relationship(back_populates="user", uselist=False)

    def __repr__(self):
        return f"<User {self.user_id} - {self.full_name} ({self.role})>"


class Master(Base):
    """Master model - additional info for users with master role."""
    __tablename__ = "masters"

    master_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.user_id"), primary_key=True)
    specialization: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    photo: Mapped[str | None] = mapped_column(String(500), nullable=True)
    rating: Mapped[float] = mapped_column(Float, default=0.0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Relationships
    user: Mapped["User"] = relationship(back_populates="master_profile")
    schedules: Mapped[List["WorkSchedule"]] = relationship(back_populates="master")
    time_slots: Mapped[List["TimeSlot"]] = relationship(back_populates="master")
    appointments: Mapped[List["Appointment"]] = relationship(
        back_populates="master", foreign_keys="Appointment.master_id"
    )
    reviews: Mapped[List["Review"]] = relationship(
        back_populates="master", foreign_keys="Review.master_id"
    )
    days_off: Mapped[List["MasterDayOff"]] = relationship(back_populates="master")

    def __repr__(self):
        return f"<Master {self.master_id} - {self.specialization}>"


class WorkSchedule(Base):
    """Work schedule for masters - weekly recurring schedule."""
    __tablename__ = "work_schedules"

    schedule_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    master_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("masters.master_id"))
    day_of_week: Mapped[int] = mapped_column(Integer)  # 0=Monday, 6=Sunday
    start_time: Mapped[time] = mapped_column(Time)
    end_time: Mapped[time] = mapped_column(Time)
    is_working: Mapped[bool] = mapped_column(Boolean, default=True)
    slot_duration: Mapped[int] = mapped_column(Integer, default=60)  # minutes

    # Relationships
    master: Mapped["Master"] = relationship(back_populates="schedules")

    # Index for faster queries
    __table_args__ = (
        Index('idx_master_day', 'master_id', 'day_of_week'),
    )

    def __repr__(self):
        return f"<WorkSchedule Master:{self.master_id} Day:{self.day_of_week}>"


class MasterDayOff(Base):
    """Master's days off - vacations, sick days, etc."""
    __tablename__ = "master_days_off"

    day_off_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    master_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("masters.master_id"))
    date: Mapped[date] = mapped_column(Date)
    reason: Mapped[str | None] = mapped_column(String(255), nullable=True)

    # Relationships
    master: Mapped["Master"] = relationship(back_populates="days_off")

    __table_args__ = (
        Index('idx_master_date', 'master_id', 'date'),
    )

    def __repr__(self):
        return f"<MasterDayOff Master:{self.master_id} Date:{self.date}>"


class TimeSlot(Base):
    """Time slots for appointments - dynamically generated from schedule."""
    __tablename__ = "time_slots"

    slot_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    master_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("masters.master_id"))
    date: Mapped[date] = mapped_column(Date)
    start_time: Mapped[time] = mapped_column(Time)
    end_time: Mapped[time] = mapped_column(Time)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True)

    # Relationships
    master: Mapped["Master"] = relationship(back_populates="time_slots")

    __table_args__ = (
        Index('idx_master_date_time', 'master_id', 'date', 'start_time'),
    )

    def __repr__(self):
        return f"<TimeSlot Master:{self.master_id} {self.date} {self.start_time}-{self.end_time}>"


class Service(Base):
    """Services offered by the salon."""
    __tablename__ = "services"

    service_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    base_duration: Mapped[int] = mapped_column(Integer)  # minutes
    base_price: Mapped[float] = mapped_column(Float)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Relationships
    appointments: Mapped[List["Appointment"]] = relationship(back_populates="service")

    def __repr__(self):
        return f"<Service {self.name} - {self.base_price}₽>"


class Appointment(Base):
    """Appointments/bookings."""
    __tablename__ = "appointments"

    appointment_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    client_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.user_id"))
    master_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("masters.master_id"))
    service_id: Mapped[int] = mapped_column(Integer, ForeignKey("services.service_id"))
    appointment_date: Mapped[date] = mapped_column(Date)
    start_time: Mapped[time] = mapped_column(Time)
    end_time: Mapped[time] = mapped_column(Time)
    status: Mapped[AppointmentStatus] = mapped_column(
        Enum(AppointmentStatus), default=AppointmentStatus.PENDING
    )
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    photo_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    cancellation_reason: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    client: Mapped["User"] = relationship(
        back_populates="client_appointments", foreign_keys=[client_id]
    )
    master: Mapped["Master"] = relationship(
        back_populates="appointments", foreign_keys=[master_id]
    )
    service: Mapped["Service"] = relationship(back_populates="appointments")
    review: Mapped["Review"] = relationship(back_populates="appointment", uselist=False)

    __table_args__ = (
        Index('idx_client_date', 'client_id', 'appointment_date'),
        Index('idx_master_date', 'master_id', 'appointment_date'),
        Index('idx_status', 'status'),
    )

    def __repr__(self):
        return f"<Appointment {self.appointment_id} - {self.appointment_date} {self.start_time}>"


class Review(Base):
    """Reviews from clients for masters."""
    __tablename__ = "reviews"

    review_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    appointment_id: Mapped[int] = mapped_column(Integer, ForeignKey("appointments.appointment_id"))
    client_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.user_id"))
    master_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("masters.master_id"))
    rating: Mapped[int] = mapped_column(Integer)  # 1-5
    comment: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    appointment: Mapped["Appointment"] = relationship(back_populates="review")
    client: Mapped["User"] = relationship(
        back_populates="client_reviews", foreign_keys=[client_id]
    )
    master: Mapped["Master"] = relationship(
        back_populates="reviews", foreign_keys=[master_id]
    )

    __table_args__ = (
        Index('idx_master_rating', 'master_id', 'rating'),
    )

    def __repr__(self):
        return f"<Review {self.review_id} - Master:{self.master_id} Rating:{self.rating}>"


class Notification(Base):
    """Notifications to be sent to users."""
    __tablename__ = "notifications"

    notification_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.user_id"))
    type: Mapped[NotificationType] = mapped_column(Enum(NotificationType))
    message: Mapped[str] = mapped_column(Text)
    is_sent: Mapped[bool] = mapped_column(Boolean, default=False)
    scheduled_time: Mapped[datetime] = mapped_column(DateTime)
    sent_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    # Relationships
    user: Mapped["User"] = relationship(back_populates="notifications")

    __table_args__ = (
        Index('idx_scheduled_sent', 'scheduled_time', 'is_sent'),
    )

    def __repr__(self):
        return f"<Notification {self.notification_id} - {self.type}>"


class ClientBonus(Base):
    """Bonus points for clients - loyalty program."""
    __tablename__ = "client_bonuses"

    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.user_id"), primary_key=True)
    bonus_points: Mapped[int] = mapped_column(Integer, default=0)
    total_visits: Mapped[int] = mapped_column(Integer, default=0)
    referral_code: Mapped[str | None] = mapped_column(String(20), unique=True, nullable=True)
    referred_by: Mapped[int | None] = mapped_column(BigInteger, nullable=True)

    # Relationships
    user: Mapped["User"] = relationship(back_populates="bonuses")

    def __repr__(self):
        return f"<ClientBonus User:{self.user_id} Points:{self.bonus_points}>"


class SalonSettings(Base):
    """Salon-wide settings."""
    __tablename__ = "salon_settings"

    setting_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    setting_key: Mapped[str] = mapped_column(String(100), unique=True)
    setting_value: Mapped[str] = mapped_column(Text)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<SalonSettings {self.setting_key}={self.setting_value}>"
