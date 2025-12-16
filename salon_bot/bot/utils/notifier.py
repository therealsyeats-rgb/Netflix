"""
Notification utilities.
"""
from aiogram import Bot
from database.models import User
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class Notifier:
    """Helper class for sending notifications to users."""

    def __init__(self, bot: Bot):
        self.bot = bot

    async def send_notification(
        self,
        user_id: int,
        text: str,
        parse_mode: str = "HTML",
        reply_markup=None
    ) -> bool:
        """
        Send notification to user.

        Args:
            user_id: User ID
            text: Message text
            parse_mode: Parse mode for text
            reply_markup: Optional reply markup

        Returns:
            True if sent successfully, False otherwise
        """
        try:
            await self.bot.send_message(
                chat_id=user_id,
                text=text,
                parse_mode=parse_mode,
                reply_markup=reply_markup
            )
            return True
        except Exception as e:
            logger.error(f"Failed to send notification to {user_id}: {e}")
            return False

    async def notify_appointment_created(
        self,
        client: User,
        master: User,
        appointment_details: str
    ) -> None:
        """Notify about new appointment creation."""
        # Notify client
        client_text = f"✅ <b>Ваша запись создана!</b>\n\n{appointment_details}\n\nОжидайте подтверждения от мастера."
        await self.send_notification(client.user_id, client_text)

        # Notify master
        master_text = f"🔔 <b>Новая запись!</b>\n\n{appointment_details}\n\nПожалуйста, подтвердите или отмените запись."
        await self.send_notification(master.user_id, master_text)

    async def notify_appointment_confirmed(
        self,
        client: User,
        appointment_details: str
    ) -> None:
        """Notify client that appointment is confirmed."""
        text = f"✅ <b>Ваша запись подтверждена!</b>\n\n{appointment_details}\n\nОжидаем вас!"
        await self.send_notification(client.user_id, text)

    async def notify_appointment_cancelled(
        self,
        user: User,
        appointment_details: str,
        reason: Optional[str] = None
    ) -> None:
        """Notify about appointment cancellation."""
        text = f"❌ <b>Запись отменена</b>\n\n{appointment_details}"

        if reason:
            text += f"\n\n<b>Причина:</b> {reason}"

        await self.send_notification(user.user_id, text)

    async def send_reminder(
        self,
        user: User,
        appointment_details: str,
        hours_before: int
    ) -> None:
        """Send appointment reminder."""
        text = f"⏰ <b>Напоминание о записи</b>\n\n"

        if hours_before == 24:
            text += "Ваша запись завтра!\n\n"
        elif hours_before == 2:
            text += "Ваша запись через 2 часа!\n\n"

        text += appointment_details

        await self.send_notification(user.user_id, text)

    async def broadcast_message(
        self,
        user_ids: list[int],
        text: str,
        parse_mode: str = "HTML"
    ) -> tuple[int, int]:
        """
        Send broadcast message to multiple users.

        Args:
            user_ids: List of user IDs
            text: Message text
            parse_mode: Parse mode

        Returns:
            Tuple of (successful_count, failed_count)
        """
        successful = 0
        failed = 0

        for user_id in user_ids:
            result = await self.send_notification(user_id, text, parse_mode)
            if result:
                successful += 1
            else:
                failed += 1

        return successful, failed
