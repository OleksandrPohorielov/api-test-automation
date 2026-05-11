import pytest


REQUIRED_USER_FIELDS = {
    "id",
    "name",
    "username",
    "email",
    "address",
    "phone",
    "website",
    "company",
}

REQUIRED_ADDRESS_FIELDS = {
    "street",
    "suite",
    "city",
    "zipcode",
    "geo",
}


@pytest.mark.smoke
def test_get_all_users(api_client, base_url):
    response = api_client.get(f"{base_url}/users")

    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) > 0
    assert REQUIRED_USER_FIELDS.issubset(users[0].keys())


@pytest.mark.smoke
def test_get_single_user(api_client, base_url):
    response = api_client.get(f"{base_url}/users/1")

    assert response.status_code == 200

    user = response.json()

    assert user["id"] == 1
    assert REQUIRED_USER_FIELDS.issubset(user.keys())
    assert REQUIRED_ADDRESS_FIELDS.issubset(user["address"].keys())


@pytest.mark.negative
def test_invalid_user_id(api_client, base_url):
    response = api_client.get(f"{base_url}/users/999999")

    assert response.status_code == 404
    assert response.json() == {}


def test_user_email_format(api_client, base_url):
    response = api_client.get(f"{base_url}/users/1")

    assert response.status_code == 200

    user = response.json()

    assert "@" in user["email"]
    assert "." in user["email"]