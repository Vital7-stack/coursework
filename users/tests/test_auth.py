import pytest

pytestmark = pytest.mark.django_db

TOKEN_URL = "/api/token/"


def test_token_obtain_with_valid_credentials(user, api_client):
    response = api_client.post(
        TOKEN_URL,
        {"email": user.email, "password": "Pass12345!"},
        format="json",
    )
    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data


def test_token_with_wrong_password(user, api_client):
    response = api_client.post(
        TOKEN_URL,
        {"email": user.email, "password": "wrong_password"},
        format="json",
    )
    assert response.status_code == 401


def test_register_user(api_client):
    response = api_client.post(
        "/api/users/register/",
        {"email": "new@example.com", "password": "Pass12345!"},
        format="json",
    )
    assert response.status_code == 201
