from django.conf import settings
from django.db import models


class Habit(models.Model):
    """Привычка: полезная или приятная, по книге «Атомные привычки»."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,          # удалил пользователя — удалились его привычки
        related_name='habits',
        verbose_name='Создатель привычки',
    )
    place = models.CharField(max_length=150, verbose_name='Место')
    time = models.TimeField(verbose_name='Время выполнения')       # «я буду [ДЕЙСТВИЕ] в [ВРЕМЯ] в [МЕСТО]»
    action = models.CharField(max_length=255, verbose_name='Действие')

    is_pleasant = models.BooleanField(
        default=False,
        verbose_name='Признак приятной привычки',  # True = приятная, False = полезная
    )
    related_habit = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,     # удалили приятную — полезная осталась без награды
        null=True,                     # можно не указывать
        blank=True,
        related_name='dependent_habits',
        verbose_name='Связанная привычка',
    )
    periodicity = models.PositiveSmallIntegerField(
        default=1,                     # по умолчанию ежедневная
        verbose_name='Периодичность в днях',  # 1 = каждый день, 7 = раз в неделю
    )
    reward = models.CharField(
        max_length=255,
        null=True, blank=True,
        verbose_name='Вознаграждение',
    )
    execution_time = models.PositiveSmallIntegerField(
        verbose_name='Время на выполнение, секунды',  # максимум 120 — валидатор
    )
    is_public = models.BooleanField(
        default=False,
        verbose_name='Публичная привычка',
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
    )
    def __str__(self):
        return f'{self.action} в {self.time} ({self.user.email})'

    class Meta:
        verbose_name = 'Привычка'
        verbose_name_plural = 'Привычки'



