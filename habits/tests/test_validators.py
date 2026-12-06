import pytest

pytestmark = pytest.mark.django_db

LIST_URL = "/api/habits/"


def make_payload(**overrides):
    data = {
        "place": "Дом",
        "time": "08:00",
        "action": "Тренировка",
        "periodicity": 1,
        "execution_time": 60,
        "is_public": False,
    }
    data.update(overrides)
    return data


def test_cannot_have_both_reward_and_related(auth_client, habit):
    """Нельзя одновременно указывать вознаграждение и связанную привычку."""
    response = auth_client.post(
        LIST_URL,
        make_payload(reward="Шоколадка", related_habit=habit.id),
        format="json",
    )
    assert response.status_code == 400


def test_execution_time_max_120(auth_client):
    response = auth_client.post(
        LIST_URL, make_payload(execution_time=150), format="json"
    )
    assert response.status_code == 400


def test_periodicity_max_7(auth_client):
    response = auth_client.post(
        LIST_URL, make_payload(periodicity=10), format="json"
    )
    assert response.status_code == 400


def test_pleasant_habit_cannot_have_reward(auth_client):
    response = auth_client.post(
        LIST_URL,
        make_payload(is_pleasant=True, reward="Тортик"),
        format="json",
    )
    assert response.status_code == 400


def test_valid_habit_creates(auth_client):
    """Контрольный тест: корректные данные проходят."""
    response = auth_client.post(LIST_URL, make_payload(), format="json")
    assert response.status_code == 201
