"""
Configuration module for the salon bot.
Loads settings from environment variables.
"""
from pydantic_settings import BaseSettings
from typing import List
import pytz


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Telegram Bot
    BOT_TOKEN: str
    ADMIN_IDS: str

    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./salon.db"

    # Redis (optional)
    REDIS_URL: str = "redis://localhost:6379"

    # Application
    TIMEZONE: str = "Europe/Moscow"
    DEBUG: bool = False

    # Salon Information
    SALON_NAME: str = "Beauty Salon"
    SALON_ADDRESS: str = "Moscow, Example Street, 1"
    SALON_PHONE: str = "+7 (999) 123-45-67"

    # Booking Settings
    MAX_BOOKING_DAYS: int = 30
    MIN_BOOKING_HOURS: int = 2
    DEFAULT_SLOT_DURATION: int = 60  # minutes

    # Notification Settings
    REMINDER_24H: bool = True
    REMINDER_2H: bool = True

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    @property
    def admin_list(self) -> List[int]:
        """Parse admin IDs from comma-separated string."""
        return [int(admin_id.strip()) for admin_id in self.ADMIN_IDS.split(",")]

    @property
    def tz(self):
        """Get timezone object."""
        return pytz.timezone(self.TIMEZONE)


# Global settings instance
settings = Settings()
