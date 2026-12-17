import pytest
from fastapi.testclient import TestClient

from user_api.api import app, repo

client = TestClient(app)


@pytest.fixture(autouse=True)
def _reset():
    repo._users.clear()
    repo._email_index.clear()


def test_01_create_user_returns_created_user():
    r = client.post("/api/v1/users", json={"name": "Ann", "email": "ann@example.com"})
    assert r.status_code == 201
    body = r.json()
    assert body["name"] == "Ann"
    assert body["email"] == "ann@example.com"
    assert "id" in body


def test_02_create_user_requires_name_and_email():
    assert client.post("/api/v1/users", json={"name": "Ann"}).status_code == 422
    assert client.post("/api/v1/users", json={"email": "a@b.c"}).status_code == 422


def test_03_create_user_rejects_invalid_email():
    r = client.post("/api/v1/users", json={"name": "A", "email": "not-email"})
    assert r.status_code == 422


def test_04_create_user_trims_name_and_rejects_blank_name():
    r = client.post("/api/v1/users", json={"name": "  Ann  ", "email": "ann@example.com"})
    assert r.json()["name"] == "Ann"
    r2 = client.post("/api/v1/users", json={"name": "   ", "email": "x@example.com"})
    assert r2.status_code == 422


def test_05_create_user_rejects_duplicate_email_case_insensitively():
    client.post("/api/v1/users", json={"name": "A", "email": "Ann@Example.com"})
    r = client.post("/api/v1/users", json={"name": "B", "email": "ann@example.com"})
    assert r.status_code == 409


def test_06_list_users_returns_empty_list():
    assert client.get("/api/v1/users").json() == []


def test_07_list_users_returns_all_created_users():
    for i in range(3):
        client.post("/api/v1/users", json={"name": f"U{i}", "email": f"u{i}@example.com"})
    assert len(client.get("/api/v1/users").json()) == 3


def test_08_get_user_returns_user_by_id():
    uid = client.post(
        "/api/v1/users", json={"name": "A", "email": "a@example.com"}
    ).json()["id"]
    r = client.get(f"/api/v1/users/{uid}")
    assert r.status_code == 200
    assert r.json()["email"] == "a@example.com"


def test_09_get_and_update_unknown_user_returns_404():
    assert client.get("/api/v1/users/nope").status_code == 404
    assert client.patch("/api/v1/users/nope", json={"name": "X"}).status_code == 404


def test_10_update_user_name():
    uid = client.post(
        "/api/v1/users", json={"name": "A", "email": "a@example.com"}
    ).json()["id"]
    r = client.patch(f"/api/v1/users/{uid}", json={"name": "B"})
    assert r.status_code == 200
    assert r.json()["name"] == "B"
    assert r.json()["email"] == "a@example.com"


def test_11_update_user_email():
    uid = client.post(
        "/api/v1/users", json={"name": "A", "email": "a@example.com"}
    ).json()["id"]
    r = client.patch(f"/api/v1/users/{uid}", json={"email": "new@example.com"})
    assert r.status_code == 200
    assert r.json()["email"] == "new@example.com"


def test_12_update_user_rejects_email_used_by_another_user():
    a = client.post(
        "/api/v1/users", json={"name": "A", "email": "a@example.com"}
    ).json()["id"]
    client.post("/api/v1/users", json={"name": "B", "email": "b@example.com"})
    r = client.patch(f"/api/v1/users/{a}", json={"email": "b@example.com"})
    assert r.status_code == 409


def test_13_update_user_rejects_empty_patch():
    uid = client.post(
        "/api/v1/users", json={"name": "A", "email": "a@example.com"}
    ).json()["id"]
    r = client.patch(f"/api/v1/users/{uid}", json={})
    assert r.status_code == 422


def test_14_delete_user_returns_204_and_removes_user():
    uid = client.post(
        "/api/v1/users", json={"name": "A", "email": "a@example.com"}
    ).json()["id"]
    assert client.delete(f"/api/v1/users/{uid}").status_code == 204
    assert client.get(f"/api/v1/users/{uid}").status_code == 404


def test_15_delete_unknown_user_returns_404():
    assert client.delete("/api/v1/users/nope").status_code == 404