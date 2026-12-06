from rest_framework.pagination import LimitOffsetPagination


class HabitPagination(LimitOffsetPagination):
    """Пагинация списка привычек: limit/offset/count/results, по 5 на страницу."""

    default_limit = 5   # сколько записей отдавать, если limit не указан
    max_limit = 20      # защита: больше 20 за один запрос фронт не получит
