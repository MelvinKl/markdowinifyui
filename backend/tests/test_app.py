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


def test_convert_preserves_original_extension(client, tmp_path):
    """Regression test for issue #1: the temp file must keep the uploaded
    filename's extension, because markitdown's converter selection keys off
    it for formats whose handling depends on it."""
    mock_result = MagicMock()
    mock_result.text_content = "content"
    captured = []

    def fake_convert(path):
        captured.append(path)
        return mock_result

    import tempfile
    real_ntf = tempfile.NamedTemporaryFile

    def ntf_with_suffix(**kwargs):
        kwargs["dir"] = str(tmp_path)
        return real_ntf(**kwargs)

    with patch("app.tempfile.NamedTemporaryFile", side_effect=ntf_with_suffix), \
         patch("app.md.convert", side_effect=fake_convert), \
         patch("app.os.unlink"):
        data = {"file": (io.BytesIO(b"x"), "report.docx")}
        response = client.post("/convert", data=data, content_type="multipart/form-data")

    assert response.status_code == 200
    assert captured and captured[0].endswith(".docx")


def test_convert_unsupported_extension_returns_500(client):
    """Regression test for issue #1: an extension markitdown cannot convert
    must surface as a 500 with an error message, not an unhandled crash."""
    with patch("app.md.convert") as mock_convert, \
         patch("app.os.unlink"):
        from markitdown import FileConversionException
        mock_convert.side_effect = FileConversionException(
            "Could not convert: unsupported file type"
        )
        data = {"file": (io.BytesIO(b"x"), "archive.xyz")}
        response = client.post("/convert", data=data, content_type="multipart/form-data")
        assert response.status_code == 500
        assert "error" in response.json
