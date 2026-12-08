import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home_status_code(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_contains_novatech(client):
    response = client.get("/")
    assert b"NovaTech" in response.data


def test_home_contains_services(client):
    response = client.get("/")
    assert b"Nuestros servicios" in response.data


def test_home_contains_contact_section(client):
    response = client.get("/")
    assert b"contacto@novatech.com" in response.data


def test_home_is_html(client):
    response = client.get("/")
    assert response.content_type.startswith("text/html")
