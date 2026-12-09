import io
import os
import pytest
from unittest.mock import patch, MagicMock
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_api_prefixed_health_endpoint(client):
    """Issue #3: the ingress routes /api/* to the backend and the frontend is
    configured with REACT_APP_API_URL=/api, so /api/health must answer too."""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_api_prefixed_convert_route_registered(client):
    """Issue #3: /api/convert must be reachable (same contract as /convert);
    a request without a file must yield the 400 contract, not a 404."""
    response = client.post("/api/convert")
    assert response.status_code == 400
    assert response.json == {"error": "No file provided"}


def test_convert_endpoint_error_no_file(client):
    response = client.post("/convert", data={}, content_type="multipart/form-data")
    assert response.status_code == 400
    assert "error" in response.json


def test_convert_endpoint_error_empty_filename(client):
    data = {"file": (io.BytesIO(b"Hello World"), "")}
    response = client.post("/convert", data=data, content_type="multipart/form-data")
    assert response.status_code == 400
    assert "error" in response.json


def test_convert_endpoint_mocked(client, tmp_path):
    """Mock the app-level Docling converter and verify the response shape."""
    mock_result = MagicMock()
    mock_document = MagicMock()
    mock_document.export_to_markdown.return_value = "# Hello World\n\nThis is a test."
    mock_result.document = mock_document

    with patch("app.converter") as mock_converter:
        mock_converter.convert.return_value = mock_result
        data = {"file": (io.BytesIO(b"Hello World"), "test.txt")}
        response = client.post("/convert", data=data, content_type="multipart/form-data")

    assert response.status_code == 200
    assert "markdown" in response.json
    assert response.json["markdown"] == "# Hello World\n\nThis is a test."
    mock_converter.convert.assert_called_once()
    # Issues #1/#6: the original filename extension must be preserved on the
    # temp file so Docling can detect the format.
    converted_path = mock_converter.convert.call_args[0][0]
    assert os.path.splitext(converted_path)[1] == ".txt"


def test_convert_preserves_original_extension(client):
    """Regression test for issue #1: an extension the converter cannot handle
    must surface through the 500 contract, not an unhandled crash."""
    with patch("app.converter") as mock_converter:
        mock_converter.convert.side_effect = RuntimeError(
            "Could not convert: unsupported file type"
        )
        data = {"file": (io.BytesIO(b"x"), "archive.xyz")}
        response = client.post("/convert", data=data, content_type="multipart/form-data")
    assert response.status_code == 500
    assert "error" in response.json


def test_convert_endpoint_error_on_conversion_failure(client):
    with patch("app.converter") as mock_converter:
        mock_converter.convert.side_effect = RuntimeError("boom")
        data = {"file": (io.BytesIO(b"not a document"), "test.bin")}
        response = client.post("/convert", data=data, content_type="multipart/form-data")

    assert response.status_code == 500
    assert "boom" in response.json["error"]


def test_convert_endpoint_real_text_file(client):
    """Real end-to-end conversion: a plain .txt file must convert without
    any large model artifacts."""
    content = "Hello from the real docling end-to-end test.\nSecond line.\n"
    data = {"file": (io.BytesIO(content.encode("utf-8")), "e2e-test.txt")}
    response = client.post("/convert", data=data, content_type="multipart/form-data")

    assert response.status_code == 200, response.json
    markdown = response.json["markdown"]
    assert "Hello from the real docling end-to-end test." in markdown
    assert "Second line." in markdown
