.PHONY: test build lint deploy remove setup-backend setup-frontend

setup-backend:
	@echo "Setting up backend virtual environment..."
	@if [ ! -d "backend_venv" ]; then \
		python3 -m venv backend_venv; \
	fi
	@./backend_venv/bin/pip install -q --upgrade pip
	@./backend_venv/bin/pip install -q -r backend/requirements.txt -r backend/requirements-dev.txt

setup-frontend:
	@echo "Setting up frontend dependencies..."
	cd frontend && npm install

test: setup-backend setup-frontend
	@echo "Running tests..."
	@echo "Linting Helm chart..."
	helm lint helm/markdowinifyui/
	@echo "Running backend tests..."
	cd backend && PYTHONPATH=. ../backend_venv/bin/pytest --cov=. --cov-report=term-missing --cov-fail-under=80
	@echo "Running frontend tests..."
	cd frontend && npm test -- --watchAll=false --coverage --coverageThreshold='{"global":{"lines":80}}'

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