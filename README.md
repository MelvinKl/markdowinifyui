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
