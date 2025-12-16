"""
Throttling middleware to prevent spam.
"""
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
import time


class ThrottlingMiddleware(BaseMiddleware):
    """Middleware to prevent users from spamming."""

    def __init__(self, rate_limit: float = 0.5):
        """
        Initialize throttling middleware.

        Args:
            rate_limit: Minimum time between messages in seconds
        """
        self.rate_limit = rate_limit
        self.user_timestamps: Dict[int, float] = {}

    async def __call__(
        self,
        handler: Callable[[Message | CallbackQuery, Dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: Dict[str, Any]
    ) -> Any:
        user_id = event.from_user.id
        current_time = time.time()

        # Check last action time
        last_time = self.user_timestamps.get(user_id, 0)

        if current_time - last_time < self.rate_limit:
            # Too fast - ignore
            if isinstance(event, CallbackQuery):
                await event.answer("⏱️ Слишком быстро! Подождите немного.")
            return

        # Update timestamp
        self.user_timestamps[user_id] = current_time

        return await handler(event, data)
