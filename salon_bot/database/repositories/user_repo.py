"""
Repository for User operations.
"""
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from database.models import User, UserRole, ClientBonus
from typing import Optional, List


class UserRepository:
    """Repository for managing users."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_user(
        self,
        user_id: int,
        full_name: str,
        phone_number: str,
        telegram_username: Optional[str] = None,
        role: UserRole = UserRole.CLIENT
    ) -> User:
        """Create a new user."""
        user = User(
            user_id=user_id,
            full_name=full_name,
            phone_number=phone_number,
            telegram_username=telegram_username,
            role=role
        )
        self.session.add(user)

        # Create bonus account for clients
        if role == UserRole.CLIENT:
            bonus = ClientBonus(user_id=user_id)
            self.session.add(bonus)

        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def get_user(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        result = await self.session.execute(
            select(User).where(User.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def get_all_users(self, role: Optional[UserRole] = None) -> List[User]:
        """Get all users, optionally filtered by role."""
        query = select(User)
        if role:
            query = query.where(User.role == role)
        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def update_user(
        self,
        user_id: int,
        **kwargs
    ) -> Optional[User]:
        """Update user fields."""
        await self.session.execute(
            update(User).where(User.user_id == user_id).values(**kwargs)
        )
        await self.session.commit()
        return await self.get_user(user_id)

    async def block_user(self, user_id: int) -> bool:
        """Block a user."""
        result = await self.update_user(user_id, is_blocked=True)
        return result is not None

    async def unblock_user(self, user_id: int) -> bool:
        """Unblock a user."""
        result = await self.update_user(user_id, is_blocked=False)
        return result is not None

    async def is_user_blocked(self, user_id: int) -> bool:
        """Check if user is blocked."""
        user = await self.get_user(user_id)
        return user.is_blocked if user else False

    async def toggle_notifications(self, user_id: int, enabled: bool) -> bool:
        """Toggle notifications for user."""
        result = await self.update_user(user_id, notifications_enabled=enabled)
        return result is not None

    async def get_user_role(self, user_id: int) -> Optional[UserRole]:
        """Get user role."""
        user = await self.get_user(user_id)
        return user.role if user else None

    async def set_user_role(self, user_id: int, role: UserRole) -> bool:
        """Set user role."""
        result = await self.update_user(user_id, role=role)
        return result is not None

    async def user_exists(self, user_id: int) -> bool:
        """Check if user exists."""
        user = await self.get_user(user_id)
        return user is not None

    async def get_clients_count(self) -> int:
        """Get total number of clients."""
        result = await self.session.execute(
            select(User).where(User.role == UserRole.CLIENT)
        )
        return len(list(result.scalars().all()))
