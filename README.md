# fdatlas-gcp

Document Q&A with RAG pipeline

## Project Structure

```
fdatlas-gcp/
├── app/         # Core agent code
│   ├── agent.py               # Main agent logic
│   ├── fast_api_app.py        # FastAPI Backend server
│   └── app_utils/             # App utilities and helpers
├── .cloudbuild/               # CI/CD pipeline configurations for Google Cloud Build
├── deployment/                # Infrastructure and deployment scripts
├── notebooks/                 # Jupyter notebooks for prototyping and evaluation
├── tests/                     # Unit, integration, and load tests
├── GEMINI.md                  # AI-assisted development guide
├── Makefile                   # Development commands
└── pyproject.toml             # Project dependencies
```

> This project uses [Gemini CLI](https://github.com/google-gemini/gemini-cli) for AI-assisted development. The project context is pre-configured in `GEMINI.md`.

## Requirements

Before you begin, ensure you have:
- **uv**: Python package manager (used for all dependency management in this project) - [Install](https://docs.astral.sh/uv/getting-started/installation/) ([add packages](https://docs.astral.sh/uv/concepts/dependencies/) with `uv add <package>`)
- **Google Cloud SDK**: For GCP services - [Install](https://cloud.google.com/sdk/docs/install)
- **Terraform**: For infrastructure deployment - [Install](https://developer.hashicorp.com/terraform/downloads)
- **make**: Build automation tool - [Install](https://www.gnu.org/software/make/) (pre-installed on most Unix-based systems)


## Quick Start

Install required packages and launch the local development environment:

```bash
make install && make playground
```

## Commands

| Command              | Description                                                                                 |
| -------------------- | ------------------------------------------------------------------------------------------- |
| `make install`       | Install dependencies using uv                                                               |
| `make playground`    | Launch local development environment                                                        |
| `make lint`          | Run code quality checks                                                                     |
| `make test`          | Run unit and integration tests                                                              |
| `make deploy`        | Deploy agent to Cloud Run                                                                   |
| `make local-backend` | Launch local development server with hot-reload                                             |
| `make setup-dev-env` | Set up development environment resources using Terraform                                   |
| `make data-ingestion`| Run data ingestion pipeline                                                                 |

For full command options and usage, refer to the [Makefile](Makefile).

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
