# RX-Label-Bot

RX-Label-Bot is a conversational AI-based system designed to replace the [existing keyword search solution](https://www.fda.gov/search?s=JARDIANCE) provided by the FDA with a natural language conversational interface for querying FDA drug labels based on AI agents.

* See the project's scope and documentation [here](SCOPE_AND_DOCUMENTATION.md).

* See the list of FDE demonstrated competencies [here](COMPETENCIES.md).

## How it works

Below is a screenshot of a regular user interaction with the FDAtlas ChatBot, where a user asks for information about a drug and the chatbot provides a concise answer with the source of the information.

![FDAtlas regular interaction](docs/fdatlas-screenshot-01.png)

The following screenshot shows the same interaction, but this time the user's question contains Personally Identifiable Information (PII). The question is blocked by the Model Armor plugin, which is part of the AI Security and Guardrails implemented in this project.

![FDAtlas PII blocked](docs/fdatlas-screenshot-02.png)

## Project Structure

```
fdatlas-gcp/
├── app/               # Core agent code
│   ├── agent.py       # Main agent logic
│   ├── fast_api_app.py # FastAPI Backend server
│   └── app_utils/     # App utilities and helpers
├── frontend/          # React + Vite frontend
│   ├── src/           # Component and style source code
│   └── public/        # Static assets
├── .cloudbuild/       # CI/CD pipeline configurations
├── deployment/        # Infrastructure and deployment scripts
├── notebooks/         # Jupyter notebooks for prototyping
├── tests/             # Unit and integration tests
├── GEMINI.md          # AI-assisted development guide
├── Makefile           # Development commands
└── pyproject.toml     # Project dependencies
```

> This project uses [Gemini CLI](https://github.com/google-gemini/gemini-cli) for AI-assisted development. The project context is pre-configured in `GEMINI.md`.

## Requirements

Before you begin, ensure you have:
- **uv**: Python package manager - [Install](https://docs.astral.sh/uv/getting-started/installation/)
- **Node.js**: For frontend development - [Install](https://nodejs.org/)
- **Google Cloud SDK**: For GCP services - [Install](https://cloud.google.com/sdk/docs/install)
- **Terraform**: For infrastructure - [Install](https://developer.hashicorp.com/terraform/downloads)

## Architecture Overview

![FDAtlas Key Architectural Components](docs/fdatlas_gcp_architecture.png)

This solution is deployed on Google Cloud and is composed of a React-based frontend and a Python FastAPI backend, both running as separate Cloud Run services. A global external HTTPS load balancer is configured to route traffic to the appropriate service based on the URL path. Authentication is handled by Identity-Aware Proxy (IAP), which secures access to the application and provides user identity to the backend. This architecture allows both frontend and backend to be served from the same domain, which eliminates the need for Cross-Origin Resource Sharing (CORS) and simplifies the overall setup.

## Quick Start

Get the full-stack app running locally:

### 1. Backend Setup
```bash
make backend-install
make backend-dev
```

### 2. Frontend Setup
Open a new terminal and run:
```bash
make frontend-install
make frontend-dev
```

Open [http://localhost:5173](http://localhost:5173) to interact with **RX-Label-Bot**.

## Commands

| Command              | Description                                                                                 |
| -------------------- | ------------------------------------------------------------------------------------------- |
| `make backend-install` | Install backend dependencies using uv                                                       |
| `make frontend-install`| Install frontend dependencies (npm)                                                         |
| `make playground`    | Launch local development environment                                                        |
| `make lint`          | Run code quality checks                                                                     |
| `make test`          | Run unit and integration tests                                                              |
| `make deploy`        | Deploy agent to Cloud Run                                                                   |
| `make backend-dev`   | Launch local development server with hot-reload                                             |
| `make frontend-dev`  | Launch React frontend in development mode                                                   |
| `make setup-dev-env` | Set up development environment resources using Terraform                                    |
| `make data-ingestion`| Run data ingestion pipeline                                                                 |

For full command options and usage, refer to the [Makefile](Makefile).

## 🖥️ Frontend & Authorization

The project includes a modern React-based frontend located in the `frontend/` directory.

### Core Features
- **React + Vite**: Fast, responsive UI with modern state management.
- **Identity-Aware Proxy (IAP)**: Authentication for secure user access for the frontend and backend.
- **Real-time Streaming**: Uses Server-Sent Events (SSE) to stream agent responses for a snappy chat experience.

### Authorization Strategy
Secure communication between the frontend and backend is handled via **Identity-Aware Proxy (IAP)** and a **Global Application Load Balancer**:
1. **Unified Domain**: Both the frontend and backend are deployed as independent Cloud Run services behind a single Load Balancer (`/*` for UI, `/api/*` for Backend).
2. **Zero-Trust Login**: Users are intercepted by Google IAP at the edge before reaching any service. Unauthenticated users are redirected to the Google login screen.
3. **Token Injection**: Upon successful login, IAP injects a cryptographic JWT asserting the user's identity via the `x-goog-iap-jwt-assertion` header.
4. **Backend Verification**: The FastAPI backend cryptographically verifies this JWT assertion to identify the user, ensuring a secure Zero-Trust architecture without requiring client-side tokens.

To start the frontend:
```bash
make frontend-install
make frontend-dev
```

## 🚦 API Design & Versioning

This project implements a staged API versioning strategy powered by FastAPI to manage application evolution:

- **Stable API (`/api/v1`)**:
  - The core application endpoints (orchestrator, chat streaming, sessions).
  - Mounted directly using the ADK framework's application instance.
  - Guaranteed backward compatibility for production workloads.

- **Beta API (`/api/v1beta`)**:
  - Endpoints or features that are ready for broader testing but may still evolve.
  - Example: `/api/v1beta/feedback` for logging system quality metrics.

- **Alpha API (`/api/v1alpha`)**:
  - Experimental or heavily under-construction endpoints.
  - Example: `/api/v1alpha/report` for early-stage report prototyping.

### Implementation Details
In `app/fast_api_app.py`:
* The stable API is mounted: `app.mount("/api/v1", adk_app)`
* Experimental stages use router inclusion with prefixes: `app.include_router(beta_router, prefix="/api/v1beta")`

---

## 🛠️ Project Management

| Command | What It Does |
|---------|--------------|
| `uvx agent-starter-pack setup-cicd` | One-command setup of entire CI/CD pipeline + infrastructure |
| `uvx agent-starter-pack upgrade` | Auto-upgrade to latest version while preserving customizations |
| `uvx agent-starter-pack extract` | Extract minimal, shareable version of your agent |

---

## Development

Edit your agent logic in `app/agent.py` and test with `make playground` - it auto-reloads on save.
Use notebooks in `notebooks/` for prototyping and Vertex AI Evaluation.
See the [development guide](https://googlecloudplatform.github.io/agent-starter-pack/guide/development-guide) for the full workflow.

## Search Strategy & Fallback

This project implements a **Graceful Degradation** strategy for information retrieval to ensure the agent remains functional across different data availability scenarios:

- **Primary Source**: **Vertex AI Search** (internal FDA Drug Label document store).
- **Secondary (Fallback)**: **Google Search** (live web grounding).
- **Unified Logic**: A custom tool in `app/tools.py` orchestrates the fallback, attempting to find answers in internal documents first before querying the web.
- **Optimized Execution**: Uses module-level caching and lazy-loading of search tools and agents to ensure low-latency performance during fallback events.

## AI Security and Guardrails

This project implements a multi-layered security architecture to ensure safe and responsible AI interactions:

- **Vertex AI Model Armor**: A centralized security layer that intercepts all agent calls to apply high-performance filters for:
    - **Responsible AI (RAI)**: Blocking sexually explicit, hate speech, harassment, and dangerous content.
    - **Adversarial Defense**: Real-time detection of prompt injection and jailbreak attempts.
    - **Malicious URIs**: Filtering links to known malicious or suspicious domains.
- **Sensitive Data Protection (SDP)**: Integration with **Cloud DLP** to automatically detect and redact Personally Identifiable Information (PII) and Protected Health Information (PHI) such as Names, SSNs, and Medical Records.
- **Prompt Hardening**: All agents (Orchestrator, Researcher, Reviewer) use instruction-level "scope locks" and anti-injection clauses to prevent deviation from the FDA Drug Label domain.
- **Security-as-Code**: All guardrails are managed via Terraform and deployed automatically with the infrastructure.

## Deployment

```bash
gcloud config set project <your-project-id>
make deploy
```
To set up your production infrastructure, run `uvx agent-starter-pack setup-cicd`.
See the [deployment guide](https://googlecloudplatform.github.io/agent-starter-pack/guide/deployment) for details.

## Observability

Built-in telemetry exports to Cloud Trace, BigQuery, and Cloud Logging.
See the [observability guide](https://googlecloudplatform.github.io/agent-starter-pack/guide/observability) for queries and dashboards.
