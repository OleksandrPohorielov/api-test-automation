import pytest


REQUIRED_POST_FIELDS = {"userId", "id", "title", "body"}
RESPONSE_TIME_LIMIT_SECONDS = 3.0


@pytest.mark.smoke
def test_get_all_posts(api_client, base_url):
    response = api_client.get(f"{base_url}/posts")

    assert response.status_code == 200

    posts = response.json()

    assert isinstance(posts, list)
    assert len(posts) > 0
    assert REQUIRED_POST_FIELDS.issubset(posts[0].keys())


@pytest.mark.smoke
def test_get_single_post(api_client, base_url):
    response = api_client.get(f"{base_url}/posts/1")

    assert response.status_code == 200

    post = response.json()

    assert post["id"] == 1
    assert REQUIRED_POST_FIELDS.issubset(post.keys())


def test_create_post(api_client, base_url):
    payload = {
        "title": "API test automation",
        "body": "Testing POST request with pytest and requests",
        "userId": 1,
    }

    response = api_client.post(f"{base_url}/posts", json=payload)

    assert response.status_code == 201

    created_post = response.json()

    assert created_post["title"] == payload["title"]
    assert created_post["body"] == payload["body"]
    assert created_post["userId"] == payload["userId"]
    assert "id" in created_post


def test_update_post(api_client, base_url):
    payload = {
        "id": 1,
        "title": "Updated title",
        "body": "Updated body",
        "userId": 1,
    }

    response = api_client.put(f"{base_url}/posts/1", json=payload)

    assert response.status_code == 200

    updated_post = response.json()

    assert updated_post["id"] == payload["id"]
    assert updated_post["title"] == payload["title"]
    assert updated_post["body"] == payload["body"]
    assert updated_post["userId"] == payload["userId"]


def test_delete_post(api_client, base_url):
    response = api_client.delete(f"{base_url}/posts/1")

    assert response.status_code == 200
    assert response.json() == {}


@pytest.mark.negative
def test_invalid_post_id(api_client, base_url):
    response = api_client.get(f"{base_url}/posts/999999")

    assert response.status_code == 404
    assert response.json() == {}


@pytest.mark.performance
def test_response_time(api_client, base_url):
    response = api_client.get(f"{base_url}/posts/1")

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < RESPONSE_TIME_LIMIT_SECONDS


@pytest.mark.parametrize(
    "endpoint, expected_status_code",
    [
        ("/posts", 200),
        ("/posts/1", 200),
        ("/posts/999999", 404),
    ],
)
def test_status_code(api_client, base_url, endpoint, expected_status_code):
    response = api_client.get(f"{base_url}{endpoint}")

    assert response.status_code == expected_status_code


def test_response_body_contains_required_fields(api_client, base_url):
    response = api_client.get(f"{base_url}/posts/1")

    assert response.status_code == 200

    post = response.json()

    for field in REQUIRED_POST_FIELDS:
        assert field in post