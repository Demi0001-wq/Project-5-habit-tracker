import requests
from django.conf import settings
from celery import shared_task
from habits.models import Habit
from django.utils import timezone
from datetime import datetime

@shared_task
def send_telegram_message(telegram_id, message):
    if not telegram_id or not settings.TELEGRAM_BOT_TOKEN:
        return
    
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
    response = requests.post(url, data={
        "chat_id": telegram_id,
        "text": message
    })
    return response.json()

@shared_task
def check_habit_reminders():
    now = timezone.now()
    current_time = now.time()
    # Find habits that should be performed today/now
    # Simplification: we check habits where 'time' is close to now
    # In a real app, you might want more complex logic for periodicity
    habits = Habit.objects.all()
    
    for habit in habits:
        # Check if habit's time is roughly now (we run this task every minute)
        habit_time = habit.time
        if habit_time.hour == current_time.hour and habit_time.minute == current_time.minute:
            user = habit.user
            if user.telegram_id:
                message = f"Reminder: It's time to {habit.action} at {habit.place}!"
                send_telegram_message.delay(user.telegram_id, message)
