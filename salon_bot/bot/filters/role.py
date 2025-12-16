"""
Filters for user roles.
"""
from aiogram.filters import BaseFilter
from aiogram.types import Message, CallbackQuery
from database.models import User, UserRole
from typing import Union


class RoleFilter(BaseFilter):
    """Filter to check user role."""

    def __init__(self, roles: Union[UserRole, list[UserRole]]):
        """
        Initialize role filter.

        Args:
            roles: Single role or list of roles
        """
        if isinstance(roles, UserRole):
            self.roles = [roles]
        else:
            self.roles = roles

    async def __call__(self, event: Union[Message, CallbackQuery], user: User = None) -> bool:
        """Check if user has required role."""
        if user is None:
            return False
        return user.role in self.roles


class IsClient(BaseFilter):
    """Filter for client role."""

    async def __call__(self, event: Union[Message, CallbackQuery], user: User = None) -> bool:
        if user is None:
            return False
        return user.role == UserRole.CLIENT


class IsMaster(BaseFilter):
    """Filter for master role."""

    async def __call__(self, event: Union[Message, CallbackQuery], user: User = None) -> bool:
        if user is None:
            return False
        return user.role == UserRole.MASTER


class IsAdmin(BaseFilter):
    """Filter for admin role."""

    async def __call__(self, event: Union[Message, CallbackQuery], user: User = None) -> bool:
        if user is None:
            return False
        return user.role == UserRole.ADMIN
