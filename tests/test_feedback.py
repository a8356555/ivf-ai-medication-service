def test_submit_feedback(client):
    payload = {
        "prediction_id": "pred_12345",
        "actual_outcome": {"dose_given": 225},
        "doctor_notes": "Patient requested higher dose."
    }
    response = client.post("/api/v1/active-learning/feedback/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "feedback_id" in data
    assert data["status"] == "received"
