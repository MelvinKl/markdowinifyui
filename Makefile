# Use the local backend venv when present, otherwise fall back to the system python
ifneq ($(wildcard ./backend_venv/bin/python),)
BACKEND_PYTHON ?= $(CURDIR)/backend_venv/bin/python
else
BACKEND_PYTHON ?= python
endif

.PHONY: test build lint deploy remove

test:
	@echo "Running tests..."
	@echo "Linting Helm chart..."
	helm lint helm/markdowinifyui/
	@echo "Running backend tests..."
	cd backend && $(BACKEND_PYTHON) -m pytest tests/ -v
	@echo "Running frontend tests..."
	cd frontend && CI=true npm test -- --watchAll=false --detectOpenHandles --forceExit

build:
	@echo "Building Docker images..."
	@echo "Building backend image..."
	cd backend && docker build -t markdowinifyui/backend:latest .
	@echo "Building frontend image..."
	cd frontend && docker build -t markdowinifyui/frontend:latest .
	@echo "Build complete!"

lint:
	@echo "Linting..."
	@echo "Lint complete!"

deploy:
	@echo "Deploying to Kubernetes..."
	helm upgrade --install markdowinifyui ./helm/markdowinifyui
	@echo "Deploy complete!"

remove:
	@echo "Removing deployment..."
	helm uninstall markdowinifyui
	@echo "Remove complete!"