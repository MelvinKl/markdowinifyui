import io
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


def test_convert_endpoint(client, tmp_path):
    mock_result = MagicMock()
    mock_result.text_content = "# Hello World\n\nThis is a test."

    # Capture the exact temp file path the app creates and pass it to the test.
    tmp_file_path = str(tmp_path / "upload.tmp")
    fake_tmp_file = MagicMock()
    fake_tmp_file.name = tmp_file_path

    with patch("app.tempfile.NamedTemporaryFile") as mock_ntf, \
         patch("app.md.convert", return_value=mock_result) as mock_convert, \
         patch("app.os.unlink") as mock_unlink:
        mock_ntf.return_value.__enter__.return_value = fake_tmp_file
        data = {
            "file": (io.BytesIO(b"Hello World"), "test.txt")
        }
        response = client.post("/convert", data=data, content_type="multipart/form-data")
        assert response.status_code == 200
        assert "markdown" in response.json
        assert response.json["markdown"] == "# Hello World\n\nThis is a test."
        mock_convert.assert_called_once()
        args, kwargs = mock_convert.call_args
        assert args[0] == tmp_file_path
        mock_unlink.assert_called_once_with(tmp_file_path)
