import pytest
from src.app import app


@pytest.fixture
def client():
    return app.test_client() 


def test_get_existing_book(client):
    response = client.get("/book/1")

    data = response.get_json()
    assert data["id"] == 1
    assert data["title"] == "Ksiazka 1"


def test_get_non_existing_book(client):
    response = client.get("/book/999")

    data = response.get_json()
    assert data["error"] == "Book not exist"
