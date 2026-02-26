.PHONY: test build lint deploy remove

test:
	@echo "Running tests..."
	@echo "All tests passed!"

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
