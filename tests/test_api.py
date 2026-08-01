from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_add_expense():
    response = client.post("/expenses", json={
        "title": "Test Lunch",
        "amount": 10.0,
        "category": "Food",
        "date": "2026-01-01"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Lunch"
    assert "id" in data


def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_filter_by_category():
    client.post("/expenses", json={
        "title": "Taxi",
        "amount": 15.0,
        "category": "Travel",
        "date": "2026-01-02"
    })
    response = client.get("/expenses?category=Travel")
    assert response.status_code == 200
    for e in response.json():
        assert e["category"] == "Travel"


def test_total():
    response = client.get("/expenses/total")
    assert response.status_code == 200
    data = response.json()
    assert "overall_total" in data
    assert "by_category" in data


def test_delete_expense():
    add_response = client.post("/expenses", json={
        "title": "To Delete",
        "amount": 5.0,
        "category": "Misc",
        "date": "2026-01-03"
    })
    expense_id = add_response.json()["id"]
    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 200


def test_delete_nonexistent_expense():
    response = client.delete("/expenses/999999")
    assert response.status_code == 200
    assert "not found" in response.json()["message"]