from app import app

client = app.test_client()


def test_health_returns_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_add_valid_numbers():
    r = client.post("/add", json={"a": 2, "b": 3})
    assert r.status_code == 200
    assert r.get_json()["result"] == 6


def test_add_rejects_text():  # negative test
    r = client.post("/add", json={"a": "abc", "b": 3})
    assert r.status_code == 400
