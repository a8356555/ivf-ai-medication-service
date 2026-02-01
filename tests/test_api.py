def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_predict_starting_dose(client):
    payload = {
        "patient": {
            "age": 32,
            "bmi": 22.5,
            "amh": 2.5,
            "afc": 15,
            "fsh": 6.5,
            "previous_cycles": 0
        }
    }
    response = client.post("/api/v1/predict/starting-dose", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "recommended_dose" in data
    assert data["unit"] == "IU"
    assert "model_version" in data

def test_predict_dose_adjustment(client):
    payload = {
        "patient": {
            "age": 30,
            "bmi": 24.0,
            "afc": 12
        },
        "context": {
            "current_dose": 200,
            "estradiol_level": 4000, # High E2, arguably should trigger reduction
            "follicle_count_10mm": 10,
            "follicle_count_14mm": 2
        }
    }
    response = client.post("/api/v1/predict/dose-adjustment", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "recommended_dose" in data
    # In mock logic, high E2 (>3000) causes -75 adjustment
    # 200 - 75 = 125
    assert data["recommended_dose"] == 125.0

def test_predict_ohss_risk(client):
    payload = {
        "patient": {
            "age": 25,
            "bmi": 20,
            "afc": 25 # High AFC -> High Risk
        }
    }
    response = client.post("/api/v1/predict/ohss-risk", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] in ["LOW", "MEDIUM", "HIGH"]
    assert data["alert"] is True  # Based on mock logic
