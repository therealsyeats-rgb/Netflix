# Telegram Bot для Салона Красоты 💅

Полнофункциональный Telegram-бот для управления записями в маникюрном салоне с разделением ролей: клиент, мастер, администратор.

## 🌟 Основные возможности

### Для клиентов
- ✅ Регистрация с именем и телефоном
- 📅 Запись на процедуры через интерактивный календарь
- 👤 Выбор мастера
- ⏰ Выбор удобного времени
- 📋 Просмотр своих записей
- ⏰ История посещений
- ⭐ Оставление отзывов
- 👤 Управление профилем
- 🔔 Напоминания о записях (за 24ч и 2ч)

### Для мастеров
- 📋 Просмотр записей (сегодня/неделя/все)
- ✅ Подтверждение/отмена записей
- 📅 Управление графиком работы
- 🏖️ Добавление отпусков и выходных
- ⭐ Просмотр отзывов
- 📊 Статистика работы
- 👤 Редактирование профиля

### Для администраторов
- 👥 Управление мастерами (добавление, редактирование, удаление)
- 📊 Общая статистика салона
- 📋 Просмотр всех записей с фильтрами
- 💰 Финансовые отчеты
- ⚙️ Управление услугами
- 📢 Рассылка сообщений клиентам
- 🚫 Черный список

## 🛠️ Технологии

- **Python 3.11+**
- **aiogram 3.4** - асинхронный фреймворк для Telegram Bot API
- **SQLAlchemy 2.0** - ORM для работы с базой данных
- **SQLite/PostgreSQL** - база данных
- **APScheduler** - планировщик задач для напоминаний
- **Pydantic** - валидация настроек

## 📁 Структура проекта

```
salon_bot/
├── bot/                      # Основной код бота
│   ├── handlers/            # Обработчики сообщений
│   │   ├── common.py        # Общие команды
│   │   ├── registration.py  # Регистрация
│   │   ├── client.py        # Клиентские обработчики
│   │   ├── master.py        # Мастерские обработчики
│   │   └── admin.py         # Админские обработчики
│   ├── keyboards/           # Клавиатуры
│   │   ├── client_kb.py
│   │   ├── master_kb.py
│   │   ├── admin_kb.py
│   │   └── calendar_kb.py
│   ├── middlewares/         # Middleware
│   │   ├── database.py      # Инжект сессии БД
│   │   ├── auth.py          # Проверка регистрации
│   │   └── throttling.py    # Защита от спама
│   ├── filters/             # Фильтры
│   │   └── role.py          # Фильтры по ролям
│   ├── states/              # FSM состояния
│   │   ├── client_states.py
│   │   ├── master_states.py
│   │   └── admin_states.py
│   ├── utils/               # Утилиты
│   │   ├── validators.py    # Валидация данных
│   │   ├── formatters.py    # Форматирование сообщений
│   │   └── notifier.py      # Уведомления
│   ├── config.py            # Конфигурация
│   └── main.py              # Точка входа
├── database/                # База данных
│   ├── models.py            # SQLAlchemy модели
│   ├── engine.py            # Подключение к БД
│   └── repositories/        # Репозитории
│       ├── user_repo.py
│       ├── appointment_repo.py
│       ├── master_repo.py
│       └── schedule_repo.py
├── services/                # Бизнес-логика
│   ├── appointment_service.py
│   ├── schedule_service.py
│   └── notification_service.py
├── scheduler/               # Планировщик задач
│   └── jobs.py
├── logs/                    # Логи
├── .env                     # Переменные окружения
├── requirements.txt         # Зависимости
└── README.md                # Документация
```

## 🚀 Установка и запуск

### 1. Клонирование репозитория

```bash
cd salon_bot
```

### 2. Создание виртуального окружения

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения

Скопируйте `.env.example` в `.env` и заполните:

```bash
cp .env.example .env
```

Отредактируйте `.env`:

```env
# Telegram Bot
BOT_TOKEN=your_bot_token_from_@BotFather
ADMIN_IDS=123456789,987654321  # Ваши Telegram ID

# Database
DATABASE_URL=sqlite+aiosqlite:///./salon.db
# Для PostgreSQL:
# DATABASE_URL=postgresql+asyncpg://user:password@localhost/salon_db

# Application
TIMEZONE=Europe/Moscow
DEBUG=False

# Salon Info
SALON_NAME=Beauty Salon
SALON_ADDRESS=Moscow, Example Street, 1
SALON_PHONE=+7 (999) 123-45-67

# Booking Settings
MAX_BOOKING_DAYS=30
MIN_BOOKING_HOURS=2
DEFAULT_SLOT_DURATION=60

# Notifications
REMINDER_24H=True
REMINDER_2H=True
```

### 5. Получение Telegram Bot Token

1. Откройте Telegram и найдите @BotFather
2. Отправьте команду `/newbot`
3. Следуйте инструкциям для создания бота
4. Скопируйте полученный токен в `.env`

### 6. Получение своего Telegram ID

1. Найдите бота @userinfobot в Telegram
2. Отправьте ему `/start`
3. Скопируйте ваш ID в `ADMIN_IDS` в `.env`

### 7. Инициализация базы данных

При первом запуске бот автоматически создаст таблицы в базе данных.

### 8. Запуск бота

```bash
python -m bot.main
```

Или:

```bash
cd bot
python main.py
```

## 📋 Инициализация данных

После первого запуска необходимо добавить услуги в базу данных. Создайте файл `init_data.py`:

```python
import asyncio
from database.engine import async_session_maker
from database.models import Service

async def init_services():
    """Initialize services in database."""
    services = [
        {
            "name": "Маникюр",
            "description": "Классический маникюр",
            "base_duration": 60,
            "base_price": 1500.0
        },
        {
            "name": "Педикюр",
            "description": "Классический педикюр",
            "base_duration": 90,
            "base_price": 2000.0
        },
        {
            "name": "Наращивание",
            "description": "Наращивание ногтей",
            "base_duration": 120,
            "base_price": 3000.0
        },
        {
            "name": "Покрытие гель-лак",
            "description": "Покрытие ногтей гель-лаком",
            "base_duration": 45,
            "base_price": 1200.0
        },
        {
            "name": "Укрепление",
            "description": "Укрепление ногтей",
            "base_duration": 60,
            "base_price": 1800.0
        },
    ]

    async with async_session_maker() as session:
        for service_data in services:
            service = Service(**service_data)
            session.add(service)
        await session.commit()

    print("✅ Services initialized!")

if __name__ == "__main__":
    asyncio.run(init_services())
```

Запустите:

```bash
python init_data.py
```

## 👥 Управление ролями

### Создание администратора

Администраторы указываются в `.env` в параметре `ADMIN_IDS`. При первом запуске `/start` им автоматически присваивается роль admin.

### Добавление мастера

1. Мастер должен сначала зарегистрироваться как клиент
2. Администратор через панель управления добавляет его в мастера
3. Роль пользователя меняется на `master`

## 🔧 Разработка

### Добавление нового обработчика

1. Создайте файл в `bot/handlers/`
2. Создайте роутер:

```python
from aiogram import Router
router = Router()

@router.message(...)
async def my_handler(message: Message):
    pass
```

3. Зарегистрируйте в `bot/main.py`:

```python
from bot.handlers import my_handler
dp.include_router(my_handler.router)
```

### Работа с базой данных

Все операции с БД выполняются через репозитории:

```python
from database.repositories import UserRepository

async def example(session: AsyncSession):
    user_repo = UserRepository(session)
    user = await user_repo.get_user(123456789)
```

### FSM (Finite State Machine)

Для многошаговых процессов используйте FSM:

```python
from aiogram.fsm.state import State, StatesGroup

class MyStates(StatesGroup):
    step1 = State()
    step2 = State()

@router.message(MyStates.step1)
async def process_step1(message: Message, state: FSMContext):
    await state.set_state(MyStates.step2)
```

## 📊 Логирование

Логи сохраняются в директории `logs/`. Уровень логирования настраивается через `DEBUG` в `.env`.

```python
import logging
logger = logging.getLogger(__name__)

logger.info("Info message")
logger.warning("Warning message")
logger.error("Error message")
```

## 🔔 Планировщик задач

Для автоматических напоминаний используется APScheduler. Создайте файл `scheduler/jobs.py`:

```python
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime, timedelta

async def send_reminders():
    """Send appointment reminders."""
    # Implementation here
    pass

def setup_scheduler():
    """Setup scheduler jobs."""
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        send_reminders,
        'interval',
        minutes=30
    )
    scheduler.start()
    return scheduler
```

## 🐳 Docker (опционально)

Создайте `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "bot.main"]
```

Создайте `docker-compose.yml`:

```yaml
version: '3.8'

services:
  bot:
    build: .
    env_file:
      - .env
    volumes:
      - ./logs:/app/logs
      - ./salon.db:/app/salon.db
    restart: unless-stopped

  postgres:  # Опционально
    image: postgres:15
    environment:
      POSTGRES_USER: salon
      POSTGRES_PASSWORD: password
      POSTGRES_DB: salon_db
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

Запуск:

```bash
docker-compose up -d
```

## 🧪 Тестирование

Для тестирования используйте pytest:

```bash
pip install pytest pytest-asyncio
pytest tests/
```

## 📝 TODO / Будущие улучшения

- [ ] Полная реализация процесса записи (booking flow)
- [ ] Интеграция с платежной системой (Telegram Payments)
- [ ] Система лояльности и бонусов
- [ ] Реферальная программа
- [ ] Экспорт отчетов в Excel/PDF
- [ ] Веб-интерфейс для администратора
- [ ] Интеграция с календарями (Google Calendar)
- [ ] Push-уведомления
- [ ] Мультиязычность
- [ ] Галерея работ салона
- [ ] Онлайн-консультации

## ❓ FAQ

**Q: Как изменить язык интерфейса?**
A: Сейчас бот поддерживает только русский язык. Для добавления других языков нужно реализовать систему i18n.

**Q: Можно ли использовать для нескольких салонов?**
A: Текущая версия рассчитана на один салон. Для нескольких салонов нужны доработки (мультитенантность).

**Q: Как сделать резервную копию данных?**
A: Для SQLite: скопируйте файл `salon.db`. Для PostgreSQL: используйте `pg_dump`.

**Q: Бот не отвечает на сообщения**
A: Проверьте:
- Правильность токена бота в `.env`
- Запущен ли бот (`python -m bot.main`)
- Логи в директории `logs/`

**Q: Как добавить нового администратора?**
A: Добавьте его Telegram ID в `ADMIN_IDS` в `.env` (через запятую).

## 📞 Поддержка

При возникновении вопросов или проблем:
1. Проверьте логи в директории `logs/`
2. Убедитесь, что все зависимости установлены
3. Проверьте правильность настроек в `.env`

## 📄 Лицензия

MIT License

## 👨‍💻 Автор

Создано с использованием современного стека Python для Telegram ботов.

---

**Примечание:** Это базовая версия бота. Для полноценной работы требуется:
1. Завершить реализацию процесса записи (booking flow с FSM)
2. Реализовать обработчики для мастеров (`bot/handlers/master.py`)
3. Реализовать обработчики для администраторов (`bot/handlers/admin.py`)
4. Добавить планировщик для напоминаний
5. Реализовать все сервисы в `services/`

Структура проекта создана с учетом best practices и готова для расширения функционала.
