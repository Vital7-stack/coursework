import pytest

pytestmark = pytest.mark.django_db

LIST_URL = "/api/habits/"


def make_payload(**overrides):
    data = {
        "place": "Дом",
        "time": "08:00",
        "action": "Выпить стакан воды",
        "periodicity": 1,
        "execution_time": 60,
        "is_public": False,
    }
    data.update(overrides)
    return data


def test_list_requires_authentication(api_client):
    response = api_client.get(LIST_URL)
    assert response.status_code == 401


def test_list_shows_own_habits(auth_client, habit):
    response = auth_client.get(LIST_URL)
    assert response.status_code == 200
    ids = [item["id"] for item in response.data["results"]]
    assert habit.id in ids


def test_pagination_fields(auth_client, habit):
    response = auth_client.get(LIST_URL)
    for key in ("count", "next", "previous", "results"):
        assert key in response.data, f"Нет ключа пагинации: {key}"


def test_create_habit(auth_client):
    response = auth_client.post(LIST_URL, make_payload(), format="json")
    assert response.status_code == 201
    assert response.data["action"] == "Выпить стакан воды"
    # привычка привязана к текущему пользователю
    assert response.data["user"]


def test_retrieve_own_habit(auth_client, habit):
    response = auth_client.get(f"{LIST_URL}{habit.id}/")
    assert response.status_code == 200
    assert response.data["id"] == habit.id


def test_update_own_habit(auth_client, habit):
    response = auth_client.patch(
        f"{LIST_URL}{habit.id}/", {"action": "Приседания"}, format="json"
    )
    assert response.status_code == 200
    assert response.data["action"] == "Приседания"


def test_delete_own_habit(auth_client, habit):
    response = auth_client.delete(f"{LIST_URL}{habit.id}/")
    assert response.status_code == 204


def test_cannot_edit_other_user_habit(auth_client, public_habit):
    response = auth_client.patch(
        f"{LIST_URL}{public_habit.id}/", {"action": "Взлом"}, format="json"
    )
    assert response.status_code == 403


def test_cannot_delete_other_user_habit(auth_client, public_habit):
    response = auth_client.delete(f"{LIST_URL}{public_habit.id}/")
    assert response.status_code == 403


def test_can_view_public_habit_of_other_user(auth_client, public_habit):
    response = auth_client.get(f"{LIST_URL}{public_habit.id}/")
    assert response.status_code == 200
    assert response.data["id"] == public_habit.id


def test_private_habit_of_other_user_not_in_list(auth_client, public_habit):
    """Чужая приватная привычка не видна в списке."""
    # public_habit публичная — создадим приватную напрямую
    from habits.models import Habit

    private = Habit.objects.create(
        user=public_habit.user,
        place="Тайга",
        time="23:00",
        action="Медитация",
        periodicity=1,
        execution_time=30,
        is_public=False,
    )
    response = auth_client.get(LIST_URL)
    ids = [item["id"] for item in response.data["results"]]
    assert private.id not in ids


def test_public_endpoint_returns_only_public(auth_client, public_habit, user):
    from habits.models import Habit

    Habit.objects.create(
        user=user,
        place="Дом",
        time="09:00",
        action="Скрытая привычка",
        periodicity=1,
        execution_time=30,
        is_public=False,
    )
    response = auth_client.get(f"{LIST_URL}public/")
    assert response.status_code == 200
    ids = [item["id"] for item in response.data["results"]]
    assert public_habit.id in ids
    assert all(
        Habit.objects.get(id=i).is_public for i in ids
    ), "В публичном списке есть непубличная привычка"
