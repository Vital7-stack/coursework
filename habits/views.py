from django.db.models import Q
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, permissions
from rest_framework.decorators import action

from habits.models import Habit
from habits.permissions import IsOwnerOrReadOnlyPublic
from habits.serializers import HabitSerializer


@extend_schema(
    summary='CRUD привычек',
    description='Список своих привычек с пагинацией, создание, '
                'просмотр/редактирование/удаление своих привычек. '
                'Чужие публичные привычки доступны только для чтения.',
    tags=['Привычки'],
)
class HabitViewSet(viewsets.ModelViewSet):
    """Полный CRUD привычек одним классом."""

    serializer_class = HabitSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnlyPublic]

    def get_queryset(self):
        user = self.request.user
        # Свои привычки (любые) + чужие только публичные
        return Habit.objects.filter(Q(user=user) | Q(is_public=True)).distinct()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @extend_schema(
        summary='Список публичных привычек',
        description='Только чтение: привычки всех пользователей '
                    'с признаком публичности. Доступно любому '
                    'авторизованному пользователю.',
        tags=['Привычки'],
    )
    @action(detail=False, methods=['get'])
    def public(self, request):
        """GET /api/habits/public/ — список публичных привычек с пагинацией."""
        queryset = self.get_queryset().filter(is_public=True)
        page = self.paginate_queryset(queryset)
        serializer = self.get_serializer(page, many=True)
        return self.get_paginated_response(serializer.data)
