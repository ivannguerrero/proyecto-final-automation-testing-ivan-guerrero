import logging

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
LOGGER = logging.getLogger(__name__)


def test_get_existing_post():
    LOGGER.info("GET existing post")
    response = requests.get(f"{BASE_URL}/posts/1", timeout=15)

    assert response.status_code == 200
    post = response.json()
    assert {"userId", "id", "title", "body"} <= post.keys()
    assert post["id"] == 1


def test_create_post():
    payload = {
        "title": "QA automation test",
        "body": "Created by the automated API test suite",
        "userId": 1,
    }
    LOGGER.info("POST a new post")
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=15)

    assert response.status_code == 201
    created_post = response.json()
    assert created_post["title"] == payload["title"]
    assert created_post["body"] == payload["body"]
    assert created_post["userId"] == payload["userId"]
    assert "id" in created_post


def test_delete_post():
    LOGGER.info("DELETE an existing post")
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=15)

    assert response.status_code == 200
    assert response.json() == {}


def test_get_missing_post_returns_not_found():
    LOGGER.info("GET a post that does not exist")
    response = requests.get(f"{BASE_URL}/posts/999999", timeout=15)

    assert response.status_code == 404
    assert response.json() == {}
