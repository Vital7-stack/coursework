import requests
from celery import shared_task
from django.conf import settings
from django.utils.timezone import localtime


@shared_task
def send_reminders():
    from .models import Habit

    now = localtime()
    current_time = now.time().replace(second=0, microsecond=0)
    today = now.date()  # ← НОВОЕ: сегодняшняя дата для проверки периодичности

    habits_to_send = Habit.objects.filter(time=current_time)

    for habit in habits_to_send:
        # ← НОВОЕ: не напоминаем, если сегодня не день этой привычки
        days_since = (today - habit.created_at.date()).days
        if days_since % habit.periodicity != 0:
            continue

        if not habit.user.telegram_chat_id:
            continue

        # --- КРАСИВЫЙ ТЕКСТ СООБЩЕНИЯ ---
        message = (
            f"⏰ Напоминание!\n\n"
            f"Твоя задача на сегодня: {habit.action}.\n"
            f"Место: {habit.place}\n"
            f"Время: {habit.time.strftime('%H:%M')}\n\n"
            f"Не откладывай! Ты справишься! 💪"
        )
        # --------------------------------

        url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": habit.user.telegram_chat_id,
            "text": message,
        }

        try:
            requests.post(url, json=payload, timeout=10)
        except Exception as e:
            print(f"Ошибка отправки в Telegram: {e}")
