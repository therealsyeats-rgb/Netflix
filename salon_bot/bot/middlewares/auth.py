"""
Authentication middleware to check user registration and role.
"""
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession
from database.repositories import UserRepository


class AuthMiddleware(BaseMiddleware):
    """Middleware to check if user is registered."""

    async def __call__(
        self,
        handler: Callable[[Message | CallbackQuery, Dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: Dict[str, Any]
    ) -> Any:
        session: AsyncSession = data.get('session')
        user_id = event.from_user.id

        user_repo = UserRepository(session)
        user = await user_repo.get_user(user_id)

        # Add user to data
        data['user'] = user
        data['user_repo'] = user_repo

        # Check if user is blocked
        if user and user.is_blocked:
            if isinstance(event, Message):
                await event.answer("🚫 Вы заблокированы. Обратитесь к администратору.")
            elif isinstance(event, CallbackQuery):
                await event.answer("🚫 Вы заблокированы. Обратитесь к администратору.", show_alert=True)
            return

        return await handler(event, data)
