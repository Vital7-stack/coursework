import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from habits.models import Habit

User = get_user_model()


@pytest.fixture
def user(db):
    return User.objects.create_user(
        email="test@example.com",
        password="Pass12345!",
    )


@pytest.fixture
def second_user(db):
    return User.objects.create_user(
        email="other@example.com",
        password="Pass12345!",
    )


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def auth_client(user, api_client):
    """Клиент с JWT-токеном пользователя user."""
    response = api_client.post(
        "/api/token/",
        {"email": user.email, "password": "Pass12345!"},
        format="json",
    )
    assert response.status_code == 200, f"Не удалось получить токен: {response.data}"
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")
    return api_client


@pytest.fixture
def auth_client2(second_user, api_client):
    """Клиент с JWT-токеном второго пользователя."""
    response = api_client.post(
        "/api/token/",
        {"email": second_user.email, "password": "Pass12345!"},
        format="json",
    )
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")
    return api_client


@pytest.fixture
def habit(user, db):
    return Habit.objects.create(
        user=user,
        place="Дом",
        time="08:00",
        action="Зарядка",
        periodicity=1,
        execution_time=60,
    )


@pytest.fixture
def public_habit(second_user, db):
    return Habit.objects.create(
        user=second_user,
        place="Парк",
        time="07:00",
        action="Пробежка",
        periodicity=1,
        execution_time=90,
        is_public=True,
    )
