# arc42 Documentation

## 1. Introduction and Goals

**MarkdowinifyUI** is a web service that converts various file formats to Markdown using Microsoft's markitdown library. Users upload a file through a web UI and receive the converted Markdown content.

### Key Goals
- Simple file-to-markdown conversion
- No persistent storage required
- Easy deployment to Kubernetes via Helm

## 2. Constraints

- No database or persistent storage
- Stateless operation
- Kubernetes deployment via Helm
- React frontend, Python backend

## 3. System Overview

```
┌─────────────┐     ┌─────────────────┐     ┌────────────────┐
│   Browser   │────▶│   React UI      │────▶│  Python API    │
│  (User)     │◀────│  (Frontend)     │◀────│  (markitdown)  │
└─────────────┘     └─────────────────┘     └────────────────┘
```

## 4. Building Blocks

### Frontend (React)
- File upload interface
- Display converted Markdown
- Simple, responsive design

### Backend (Python + markitdown)
- REST API endpoint for file upload
- Uses markitdown for conversion
- Returns Markdown to client

### Infrastructure
- Helm chart for Kubernetes
- Docker containers for both services

## 5. User Interface

1. User opens web UI
2. User selects a file to upload
3. File is sent to backend API
4. Backend converts file to Markdown using markitdown
5. Markdown is displayed to user

## 6. Glossary

- **markitdown**: Microsoft library for converting various formats to Markdown
- **Helm**: Kubernetes package manager
- **React**: JavaScript library for building user interfaces
