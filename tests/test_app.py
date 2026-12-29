from app import app


def test_health():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_predict():
    client = app.test_client()

    response = client.post("/predict", json={
        "cpu": "Intel Core i7",
        "ram": 16,
        "storage": 512,
        "gpu": "RTX 3050"
    })

    assert response.status_code == 200

    data = response.get_json()

    assert isinstance(data["price"], (int, float))
    assert data["price"] > 0
    assert data["currency"] == "EUR"


def test_invalid_input():
    client = app.test_client()

    response = client.post("/predict", json={
        "cpu": "Intel Core i7",
        "ram": -16
    })

    assert response.status_code == 400


def test_invalid_json():
    client = app.test_client()

    response = client.post(
        "/predict",
        data="invalid json",
        content_type="application/json"
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Invalid JSON"