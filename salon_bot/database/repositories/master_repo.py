"""
Repository for Master operations.
"""
from sqlalchemy import select, update, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from database.models import Master, User, UserRole, Review
from typing import Optional, List


class MasterRepository:
    """Repository for managing masters."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_master(
        self,
        master_id: int,
        specialization: str,
        description: Optional[str] = None,
        photo: Optional[str] = None
    ) -> Master:
        """Create a new master profile."""
        master = Master(
            master_id=master_id,
            specialization=specialization,
            description=description,
            photo=photo,
            is_active=True
        )
        self.session.add(master)
        await self.session.commit()
        await self.session.refresh(master)
        return master

    async def get_master(self, master_id: int) -> Optional[Master]:
        """Get master by ID with user data."""
        result = await self.session.execute(
            select(Master)
            .options(selectinload(Master.user))
            .where(Master.master_id == master_id)
        )
        return result.scalar_one_or_none()

    async def get_all_masters(self, active_only: bool = True) -> List[Master]:
        """Get all masters."""
        query = select(Master).options(selectinload(Master.user))

        if active_only:
            query = query.where(Master.is_active == True)

        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def update_master(
        self,
        master_id: int,
        **kwargs
    ) -> Optional[Master]:
        """Update master fields."""
        await self.session.execute(
            update(Master).where(Master.master_id == master_id).values(**kwargs)
        )
        await self.session.commit()
        return await self.get_master(master_id)

    async def activate_master(self, master_id: int) -> bool:
        """Activate a master."""
        result = await self.update_master(master_id, is_active=True)
        return result is not None

    async def deactivate_master(self, master_id: int) -> bool:
        """Deactivate a master."""
        result = await self.update_master(master_id, is_active=False)
        return result is not None

    async def delete_master(self, master_id: int) -> bool:
        """Delete a master (and set user role back to client)."""
        # First deactivate
        await self.deactivate_master(master_id)

        # Update user role
        await self.session.execute(
            update(User)
            .where(User.user_id == master_id)
            .values(role=UserRole.CLIENT)
        )
        await self.session.commit()
        return True

    async def update_master_rating(self, master_id: int) -> Optional[float]:
        """Recalculate and update master's rating based on reviews."""
        result = await self.session.execute(
            select(func.avg(Review.rating))
            .where(Review.master_id == master_id)
        )
        avg_rating = result.scalar_one_or_none()

        if avg_rating is not None:
            await self.update_master(master_id, rating=float(avg_rating))
            return float(avg_rating)
        return None

    async def master_exists(self, master_id: int) -> bool:
        """Check if master exists."""
        master = await self.get_master(master_id)
        return master is not None
