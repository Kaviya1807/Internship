
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def create_test_note():
    response = client.post(
        "/notes/",
        json={
            "title": "Pytest Note",
            "content": "Testing FastAPI"
        }
    )
    return response.json()["id"]


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_create_note():
    response = client.post(
        "/notes/",
        json={
            "title": "Test Note",
            "content": "Test Content"
        }
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Test Note"
    client.delete(f"/notes/{response.json()['id']}")


def test_get_notes():
    response = client.get("/notes/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_note_by_id():
    note_id = create_test_note()
    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["id"] == note_id
    client.delete(f"/notes/{note_id}")


def test_update_note():
    note_id = create_test_note()
    response = client.put(
        f"/notes/{note_id}",
        json={
            "title": "Updated Note",
            "content": "Updated Content"
        }
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Note"
    client.delete(f"/notes/{note_id}")


def test_delete_note():
    note_id = create_test_note()
    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 200


def test_note_not_found():
    response = client.get("/notes/999999")
    assert response.status_code == 404


def test_validation_error():
    response = client.post(
        "/notes/",
        json={
            "title": "",
            "content": "Test Content"
        }
    )
    assert response.status_code == 422

def test_create_message():
    response = client.post(
        "/messages/",
        json={
            "user_message": "Test Hello",
            "bot_response": "Test Reply"
        }
    )

    assert response.status_code == 200
    assert response.json()["user_message"] == "Test Hello"
    assert response.json()["bot_response"] == "Test Reply"


def test_get_messages():
    response = client.get("/messages/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
