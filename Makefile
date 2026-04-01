

# ==============================================================================
# Installation & Setup
# ==============================================================================

# Install backend dependencies using uv package manager
backend-install:
	@command -v uv >/dev/null 2>&1 || { echo "uv is not installed. Installing uv..."; curl -LsSf https://astral.sh/uv/0.8.13/install.sh | sh; source $HOME/.local/bin/env; }
	uv sync

# ==============================================================================
# Playground Targets
# ==============================================================================

# Launch local dev playground
playground:
	@echo "==============================================================================="
	@echo "| 🚀 Starting your agent playground...                                        |"
	@echo "|                                                                             |"
	@echo "| 💡 Try asking: How to save a pandas dataframe to CSV?                       |"
	@echo "|                                                                             |"
	@echo "| 🔍 IMPORTANT: Select the 'app' folder to interact with your agent.          |"
	@echo "==============================================================================="
	uv run adk web . --port 8501 --reload_agents

# ==============================================================================
# Local Development Commands
# ==============================================================================

# Launch backend dev server with hot-reload
# Usage: make backend-dev [PORT=8000] - Specify PORT for parallel scenario testing
backend-dev:
	uv run uvicorn app.fast_api_app:app --host localhost --port $(or $(PORT),8000) --reload

# Launch frontend dev server
frontend-dev:
	cd frontend && npm run dev

# ==============================================================================
# Backend Deployment Targets
# ==============================================================================

# Deploy both backend and frontend remotely
deploy: backend-deploy frontend-deploy

# Deploy the Python FastAPI backend
# Usage: make backend-deploy [PORT=8080] - Specify container port
backend-deploy:
	PROJECT_ID=$$(gcloud config get-value project) && \
	gcloud beta run deploy fdatlas-gcp-backend \
		--source . \
		--memory "4Gi" \
		--project $$PROJECT_ID \
		--region "us-central1" \
		--allow-unauthenticated \
		--no-cpu-throttling \
		--ingress "internal-and-cloud-load-balancing" \
		--labels "created-by=adk" \
		--update-build-env-vars "AGENT_VERSION=$(shell awk -F'"' '/^version = / {print $$2}' pyproject.toml || echo '0.0.0')" \
		--update-env-vars \
		"DATA_STORE_ID=fdatlas-gcp-collection_documents,DATA_STORE_REGION=global" \
		$(if $(PORT),--port=$(PORT))

# Deploy the React NGINX frontend
frontend-deploy:
	PROJECT_ID=$$(gcloud config get-value project) && \
	gcloud beta run deploy fdatlas-gcp-frontend \
		--source ./frontend \
		--memory "1Gi" \
		--project $$PROJECT_ID \
		--region "us-central1" \
		--allow-unauthenticated \
		--ingress "internal-and-cloud-load-balancing" \
		--labels "created-by=adk"


# ==============================================================================
# Data Ingestion (Vertex AI Search)
# ==============================================================================

# Set up Vertex AI Search datastore (GCS bucket, data connector, search engine)
setup-datastore:
	PROJECT_ID=$$(gcloud config get-value project) && \
	(cd deployment/terraform/dev && terraform init && \
	terraform apply --var-file vars/env.tfvars --var dev_project_id=$$PROJECT_ID --auto-approve \
		-target=google_discovery_engine_search_engine.search_engine_dev)

# Upload sample data and trigger initial sync
data-ingestion:
	PROJECT_ID=$$(gcloud config get-value project) && \
	DATA_STORE_REGION=$$(grep 'data_store_region' deployment/terraform/dev/vars/env.tfvars | sed 's/.*= *"//;s/".*//') && \
	gcloud storage cp sample_data/* gs://$$PROJECT_ID-fdatlas-gcp-docs/ && \
	uv run deployment/terraform/scripts/start_connector_run.py $$PROJECT_ID $$DATA_STORE_REGION fdatlas-gcp-collection --wait

# Trigger an on-demand sync for the GCS Data Connector
sync-data:
	PROJECT_ID=$$(gcloud config get-value project) && \
	DATA_STORE_REGION=$$(grep 'data_store_region' deployment/terraform/dev/vars/env.tfvars | sed 's/.*= *"//;s/".*//') && \
	uv run deployment/terraform/scripts/start_connector_run.py $$PROJECT_ID $$DATA_STORE_REGION fdatlas-gcp-collection --wait

# ==============================================================================
# Infrastructure Setup
# ==============================================================================

# Set up development environment resources using Terraform
setup-dev-env:
	if [ -f .env ]; then set -a; . ./.env; set +a; fi; \
	PROJECT_ID=$$(gcloud config get-value project) && \
	(cd deployment/terraform/dev && terraform init && terraform apply --var-file vars/env.tfvars --var dev_project_id=$$PROJECT_ID --auto-approve)

# ==============================================================================
# Testing & Code Quality
# ==============================================================================

# Run unit and integration tests
test:
	uv sync --dev
	uv run pytest tests/unit && uv run pytest tests/integration

# Run only unit tests
test-unit:
	uv sync --dev
	uv run pytest tests/unit

# Run only integration tests
test-integration:
	uv sync --dev
	uv run pytest tests/integration

# ==============================================================================
# Agent Evaluation
# ==============================================================================

# Run agent evaluation using ADK eval
# Usage: make eval [EVALSET=tests/eval/evalsets/basic.evalset.json] [EVAL_CONFIG=tests/eval/eval_config.json]
eval:
	@echo "==============================================================================="
	@echo "| Running Agent Evaluation                                                    |"
	@echo "==============================================================================="
	uv sync --dev --extra eval
	uv run adk eval ./app $${EVALSET:-tests/eval/evalsets/comprehensive.evalset.json} \
		$(if $(EVAL_CONFIG),--config_file_path=$(EVAL_CONFIG),$(if $(wildcard tests/eval/eval_config.json),--config_file_path=tests/eval/eval_config.json,))

# Run evaluation with all evalsets
eval-all:
	@echo "==============================================================================="
	@echo "| Running All Evalsets                                                        |"
	@echo "==============================================================================="
	@for evalset in tests/eval/evalsets/*.evalset.json; do \
		echo ""; \
		echo "▶ Running: $$evalset"; \
		$(MAKE) eval EVALSET=$$evalset || exit 1; \
	done
	@echo ""
	@echo "✅ All evalsets completed"

# Run code quality checks (codespell, ruff, ty)
lint:
	uv sync --dev --extra lint
	uv run codespell
	uv run ruff check . --diff
	uv run ruff format . --check --diff
	uv run ty check .

# ==============================================================================
# Frontend (React + Firebase)
# ==============================================================================

# Install frontend dependencies
frontend-install:
	cd frontend && npm install

# Build the frontend for production
frontend-build:
	cd frontend && npm run build

# Deploy the frontend to Cloud Run natively
frontend-deploy: deploy-frontend