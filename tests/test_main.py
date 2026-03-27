from fastapi.testclient import TestClient

from main import app
from models.models import Sheep

client = TestClient(app)

def test_read_sheep():
    response = client.get("/Sheep/1")

    assert response.status_code == 200

    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "ewe"
    }

def test_add_sheep():
    new_sheep = {
        "id": 7,
        "name": "Looloo",
        "breed": "Suffolk",
        "sex": "ewe"
    }

    response = client.post("/Sheep", json=new_sheep)

    assert response.status_code == 201

    assert response.json() == {
        "id": 7,
        "name": "Looloo",
        "breed": "Suffolk",
        "sex": "ewe"
    }

    response = client.get("/Sheep/7")

    assert response.status_code == 200