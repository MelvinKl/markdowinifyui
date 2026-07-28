import io
import pytest
from unittest.mock import patch, MagicMock
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}

def test_convert_endpoint(client):
    # Mock the markitdown convert method to return a fake result
    mock_result = MagicMock()
    mock_result.text_content = "# Hello World\n\nThis is a test."
    
    with patch('app.md.convert', return_value=mock_result) as mock_convert:
        data = {
            'file': (io.BytesIO(b'Hello World'), 'test.txt')
        }
        response = client.post('/convert', data=data, content_type='multipart/form-data')
        assert response.status_code == 200
        assert 'markdown' in response.json
        assert response.json['markdown'] == "# Hello World\n\nThis is a test."
        # Ensure the mock was called with the correct arguments
        mock_convert.assert_called_once()
        # The arguments passed are (file_content, filename)
        args, kwargs = mock_convert.call_args
        assert args[0] == b'Hello World'
        assert args[1] == 'test.txt'