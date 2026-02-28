import pytest
from app import app
import io


@pytest.fixture
def client():
    app.config["TESTING"] = False
    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"


def test_convert_no_file(client):
    response = client.post("/convert")
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data
    assert data["error"] == "No file provided"


def test_convert_empty_filename(client):
    data = {"file": (io.BytesIO(b"content"), "")}
    response = client.post("/convert", data=data, content_type="multipart/form-data")
    assert response.status_code == 400
    data_json = response.get_json()
    assert "error" in data_json
    assert data_json["error"] == "Empty filename"


def test_convert_text_file(client):
    text_content = b"Hello, World!"
    data = {"file": (io.BytesIO(text_content), "test.txt")}
    response = client.post("/convert", data=data, content_type="multipart/form-data")
    if response.status_code == 500:
        data_json = response.get_json()
        print(f"Error: {data_json.get('error')}")
    assert response.status_code == 200
    data_json = response.get_json()
    assert "markdown" in data_json


def test_convert_invalid_file(client):
    data = {"file": (io.BytesIO(b"invalid content"), "test.xyz")}
    response = client.post("/convert", data=data, content_type="multipart/form-data")
    assert response.status_code == 200
    data_json = response.get_json()
    assert "markdown" in data_json
    assert data_json["markdown"] == "invalid content"
