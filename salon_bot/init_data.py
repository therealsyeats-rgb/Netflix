"""
Initialize database with sample data.
"""
import asyncio
from database.engine import async_session_maker, init_db
from database.models import Service


async def init_services():
    """Initialize services in database."""
    services = [
        {
            "name": "Маникюр",
            "description": "Классический маникюр с обработкой кутикулы",
            "base_duration": 60,
            "base_price": 1500.0,
            "is_active": True
        },
        {
            "name": "Педикюр",
            "description": "Классический педикюр с обработкой стоп",
            "base_duration": 90,
            "base_price": 2000.0,
            "is_active": True
        },
        {
            "name": "Наращивание",
            "description": "Наращивание ногтей гелем или акрилом",
            "base_duration": 120,
            "base_price": 3000.0,
            "is_active": True
        },
        {
            "name": "Покрытие гель-лак",
            "description": "Покрытие ногтей гель-лаком с дизайном",
            "base_duration": 45,
            "base_price": 1200.0,
            "is_active": True
        },
        {
            "name": "Укрепление",
            "description": "Укрепление ногтей акриловой пудрой или базой",
            "base_duration": 60,
            "base_price": 1800.0,
            "is_active": True
        },
    ]

    print("Initializing database...")
    await init_db()
    print("✅ Database initialized!")

    print("\nAdding services...")
    async with async_session_maker() as session:
        for service_data in services:
            service = Service(**service_data)
            session.add(service)
            print(f"  + {service_data['name']} - {service_data['base_price']}₽")

        await session.commit()

    print("\n✅ All services added successfully!")
    print("\nYou can now run the bot with: python -m bot.main")


if __name__ == "__main__":
    asyncio.run(init_services())
