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

## License

MIT
