# MarkdowinifyUI

A Kubernetes-based service that provides a web UI for converting various file formats to Markdown using [markitdown](https://github.com/microsoft/markitdown).

## Overview

- **UI**: React-based web interface
- **Backend**: Python service using markitdown
- **Deployment**: Helm chart for Kubernetes
- **Storage**: None (stateless - files are processed and returned immediately)

## Quick Start

```bash
# Build and deploy to Kubernetes
make deploy

# Remove deployment
make remove
```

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


## Testing

To run tests locally, execute:

```bash
make test
```

This will run the test suite for the application.

