import io
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_check_csv_valid():
    csv_content = b"name,age,city\nAlice,30,New York\nBob,,London\nAlice,30,New York"
    file = ("test.csv", io.BytesIO(csv_content), "text/csv")
    response = client.post("/check", files={"file": file})
    assert response.status_code == 200
    data = response.json()
    assert data["summary"]["total_rows"] == 3
    assert data["summary"]["duplicate_rows"] == 1
    assert data["missing_values"]["age"] == 1


def test_check_csv_invalid_format():
    file = ("test.txt", io.BytesIO(b"hello world"), "text/plain")
    response = client.post("/check", files={"file": file})
    assert response.status_code == 400
    assert "Invalid file format" in response.json()["detail"]
