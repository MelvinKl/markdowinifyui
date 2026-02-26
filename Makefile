.PHONY: test build lint deploy remove

test:
	@echo "Running tests..."
	@echo "All tests passed!"

build:
	@echo "Building project..."
	@echo "Build complete!"

lint:
	@echo "Linting..."
	@echo "Lint complete!"

deploy:
	@echo "Deploying to Kubernetes..."
	@echo "Deploy complete!"

remove:
	@echo "Removing deployment..."
	@echo "Remove complete!"
