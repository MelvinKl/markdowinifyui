# arc42 Documentation

## 1. Introduction and Goals

**MarkdowinifyUI** is a web service that converts various file formats to Markdown using the [Docling](https://docling-project.github.io/docling/) library (v2). Users upload a file through a web UI and receive the converted Markdown content.

### Key Goals
- Simple file-to-markdown conversion
- No persistent storage required
- Easy deployment to Kubernetes via Helm

## 2. Constraints

- No database or persistent storage
- Stateless operation
- Kubernetes deployment via Helm
- React frontend, Python backend

### Resources / deployment sizing

Backend conversion memory budget (issue #7): the Docling 2 default pipeline
(layout + TableFormer + OCR engines) needs several hundred MB of model
artifacts on disk plus the torch runtime, so the backend container is sized
at 1000m/2048Mi limits and 500m/1024Mi requests. The previous 512Mi limit
was sized for the lightweight markitdown stack and would risk OOMKill with
Docling 2. Values live in the Helm chart and must be mirrored in the gitops
values repo (`gitops/values/markdownifyui.yaml`) at deploy time.

## 3. System Overview

```
┌─────────────┐     ┌─────────────────┐     ┌────────────────┐
│   Browser   │────▶│   React UI      │────▶│  Python API    │
│  (User)     │◀────│  (Frontend)     │◀────│  (Docling 2)   │
└─────────────┘     └─────────────────┘     └────────────────┘
```

## 4. Building Blocks

### Frontend (React)
- File upload interface
- Display converted Markdown
- Simple, responsive design

### Backend (Python + Docling 2)
- REST API endpoint for file upload
- Uses Docling 2's DocumentConverter for conversion
- Returns Markdown to client

### Infrastructure
- Helm chart for Kubernetes
- Docker containers for both services

## 5. User Interface

1. User opens web UI
2. User selects a file to upload
3. File is sent to backend API
4. Backend converts file to Markdown using Docling 2
5. Markdown is displayed to user

## 6. Glossary

- **Docling**: IBM/docling-project library for converting various document formats to Markdown
- **Helm**: Kubernetes package manager
- **React**: JavaScript library for building user interfaces
