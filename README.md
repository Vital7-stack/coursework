# Трекер полезных привычек

Бэкенд-приложение на Django REST Framework для отслеживания полезных привычек: 
создание, редактирование, напоминания в Telegram и просмотр публичных привычек других пользователей.

## Стек

- Python 3.14, Django 6.0, Django REST Framework
- JWT-авторизация (SimpleJWT)
- PostgreSQL / SQLite (настраивается через .env)
- Celery + Redis — отложенные напоминания
- Swagger (drf-spectacular) — документация API
- pytest + pytest-django + pytest-cov — тесты

## Запуск проекта

1. Клонировать репозиторий и создать виртуальное окружение:
    ```bash
    python -m venv venv
    source venv/bin/activate       # Linux/Mac
    venv\Scripts\activate          # Windows
    ```

2. Установить зависимости:
    ```bash
    pip install -r requirements.txt
    ```

3. Создать файл `.env` в корне (рядом с manage.py):
    
    SECRET_KEY=ваш-секретный-ключ
    DEBUG=True
    DB_NAME=habits
    DB_USER=postgres
    DB_PASSWORD=ваш-пароль-от-базы
    DB_HOST=localhost
    DB_PORT=5432
    CORS_ALLOWED_ORIGINS=http://localhost:3000
    CELERY_BROKER_URL=redis://localhost:6379/0
    TELEGRAM_BOT_TOKEN=токен-вашего-бота

4. Применить миграции и создать суперпользователя:
    ```bash
    python manage.py migrate
    python manage.py createsuperuser
    ```

5. Запустить сервер:
    ```bash
    python manage.py runserver
    ```

## Документация API

После запуска доступны:
- Swagger UI: http://127.0.0.1:8000/api/docs/
- Схема OpenAPI: http://127.0.0.1:8000/api/schema/

## Основные эндпоинты

| Метод | Путь | Описание |
|-------|------|----------|
| POST | /api/token/ | Получение JWT-токена (email + пароль) |
| POST | /api/users/ | Регистрация пользователя |
| GET/POST | /api/habits/ | Список своих привычек / создание |
| GET/PUT/PATCH/DELETE | /api/habits/{id}/ | Просмотр/изменение/удаление своей привычки |
| GET | /api/habits/public/ | Список публичных привычек (только чтение) |

## Права доступа

- Неавторизованный пользователь: доступ запрещён (401).
- Авторизованный видит и редактирует **только свои** привычки.
- Чужие **публичные** привычки — только для чтения (по ID и через /public/).
- Привычки с `is_pleasant=True` доступны для привязки как related_habit.

## Валидация привычек

- Исключено одновременное указание вознаграждения и связанной привычки.
- Время выполнения не больше 120 секунд.
- Периодичность от 1 до 7 дней.
- Связанная привычка и вознаграждение — только у приятных привычек нельзя указывать вознаграждение.
- Связанная привычка должна быть pleasant-привычкой.

## Тесты

```bash
pytest --cov=habits --cov=users --cov-report=term-missing
