import app as house


def test_health_response():
    response = house.app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_predict_returns_numeric_estimate():
    response = house.app.test_client().post(
        "/predict", json={"area_sqft": 1200, "bedrooms": 2, "age_years": 10}
    )
    assert response.status_code == 200
    assert isinstance(response.json["estimated_price_usd"], float)


def test_rejects_invalid_bedroom_count_and_missing_values():
    client = house.app.test_client()
    assert client.post(
        "/predict", json={"area_sqft": 1200, "bedrooms": 0, "age_years": 2}
    ).status_code == 400
    assert client.post("/predict", json={}).status_code == 400
    assert client.post(
        "/predict", json={"area_sqft": 1200, "bedrooms": 2.5, "age_years": 2}
    ).status_code == 400
