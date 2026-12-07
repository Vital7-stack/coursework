from unittest.mock import patch

import pytest
from django.utils import timezone

from habits.models import Habit
from habits.tasks import send_reminders


@pytest.mark.django_db
def test_send_reminders_calls_telegram(user):
    user.telegram_chat_id = "123456"
    user.save()

    now = timezone.localtime()
    Habit.objects.create(
        user=user,
        place="Дом",
        time=now.time().replace(second=0, microsecond=0),
        action="Зарядка",
        periodicity=1,
        execution_time=60,
    )

    with patch("habits.tasks.requests.post") as post:
        send_reminders()

    post.assert_called_once()
