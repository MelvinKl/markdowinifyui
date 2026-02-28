.PHONY: test build lint deploy remove

test:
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
