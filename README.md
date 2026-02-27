# Habit Tracker Backend

A robust backend for an Atomic Habits-inspired tracker built with Django Rest Framework, Celery, and Telegram integration.

## Features
- JWT Authentication: Secure user registration and token-based login.
- Habit Management: Create, view, edit, and delete personal habits with built-in validation.
- Public Habits: Browse habits shared by other users.
- Telegram Notifications: Automated reminders for your habits sent directly to your Telegram bot.
- Celery & Redis: Background task processing for efficient reminder scheduling.
- Swagger Documentation: Interactive API documentation.

## Setup Requirements
- Python 3.x
- Redis server (for Celery)
- Telegram Bot Token (get one from @BotFather)

## Configuration
1. Clone the repository.
2. Create a `.env` file based on the provided implementation plan:
   ```env
   SECRET_KEY=your_secret_key
   DEBUG=True
   TELEGRAM_BOT_TOKEN=your_bot_token
   CELERY_BROKER_URL=redis://localhost:6379/0
   CELERY_RESULT_BACKEND=redis://localhost:6379/0
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Project
1. Apply migrations:
   ```bash
   python manage.py migrate
   ```
2. Start the development server:
   ```bash
   python manage.py runserver
   ```
3. Start Celery worker:
   ```bash
   celery -A config worker --loglevel=info
   ```
4. Start Celery Beat:
   ```bash
   celery -A config beat --loglevel=info
   ```

## API Documentation
Once the server is running, visit:
- Swagger: `http://127.0.0.1:8000/swagger/`
- Redoc: `http://127.0.0.1:8000/redoc/`

## Testing
To run tests and check coverage:
```bash
coverage run --source='.' manage.py test
coverage report
```
