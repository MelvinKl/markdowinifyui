# MarkdowinifyUI

A Kubernetes-based service that provides a web UI for converting various file formats to Markdown using [markitdown](https://github.com/microsoft/markitdown).

## Overview

- **UI**: React-based web interface
- **Backend**: Python service using markitdown
- **Deployment**: Helm chart for Kubernetes
- **Storage**: None (stateless - files are processed and returned immediately)
- **Resource sizing** (issue #7): backend container runs with 1000m/2048Mi
  limits and 500m/1024Mi requests to accommodate Docling 2 model artifacts
  (layout + TableFormer + OCR) and the torch runtime; the previous 512Mi
  budget was sized for the lightweight markitdown stack. Mirror the values in
  the gitops values repo (`gitops/values/markdownifyui.yaml`) at deploy time.

## Quick Start

```bash
# Build and deploy to Kubernetes
make deploy

# Remove deployment
make remove
```

## API

### `POST /convert`

Converts an uploaded file to Markdown.

**Request:** Multipart form-data with a `file` field containing the file to convert.

**Response:** JSON object with a `markdown` field containing the converted Markdown text.

**Behavior:** The uploaded file is saved to a temporary file on disk, and the file path is passed to `markitdown`'s `convert()` method. This approach is used because `markitdown` expects a file path (not raw bytes) for proper handling of certain file formats (e.g., images embedded in documents). The temporary file is cleaned up after conversion.

**Example:**

```bash
curl -X POST -F "file=@document.pdf" http://localhost:8080/convert
```

```json
{"markdown": "# Converted Content..."}
```

## Testing

Run the test suite to verify backend and frontend functionality:

```bash
# Run all tests with coverage reporting (requires 80% minimum coverage)
make test

# Run backend tests only
cd backend && PYTHONPATH=. ../backend_venv/bin/pytest --cov=. --cov-report=term-missing --cov-fail-under=80

# Run frontend tests only
cd frontend && npm test
```

The test suite includes:
- **Backend tests**: Flask API endpoint tests for health check and file conversion
- **Frontend tests**: React component tests for UI interactions and state management
- **Coverage**: Both backend and frontend maintain >80% code coverage

Test dependencies for the backend (e.g., `pytest`, `pytest-cov`) are kept separate from production dependencies in `backend/requirements-dev.txt`. `make setup-backend` (and the `make test` target, which invokes it) installs both `requirements.txt` and `requirements-dev.txt`.

## CI/CD

Docker images are automatically built and pushed to GitHub Container Registry (ghcr.io) on every push to the `main` branch. You can also manually trigger the build via the GitHub Actions workflow.

Tests are automatically run on every pull request against the `main` branch.

## License

MIT


## Helm Chart Configuration

The Helm chart includes an `architecture` field under both `image.backend` and `image.frontend` to allow specifying the architecture suffix for the image tag (e.g., `arm64`). By default, it is empty, which uses the exact tag specified. To use an architecture-specific image, set the architecture field to the desired suffix (e.g., `arm64`), which will result in the image tag being `<tag>-<architecture>`.

For example:

```yaml
image:
  backend:
    repository: ghcr.io/melvinkl/markdowinifyui/backend
    tag: latest
    architecture: arm64
```

This would pull the image `ghcr.io/melvinkl/markdowinifyui/backend:latest-arm64`.




