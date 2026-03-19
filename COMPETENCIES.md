## AI/ML Engineering

### Agentic & Multi-Agent Systems
FDAtlas: ADK multi-agent orchestration using a centralized OrchestratorAgent for task delegation; Specialized ResearcherAgent for domain-specific information retrieval; ReviewerAgent for independent clinical quality control; Persistent agent state management using an asynchronous PostgreSQL-backed session service.

* **Links**
  * [Orchestrator Agent Definition](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/agent.py?ref_type=heads#L21-25)
  * [Specialized Sub-Agents](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/app/subagents?ref_type=heads)
  * [Agent Tools](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads)

### Retrieval & Data Engineering (RAG)
FDAtlas: Managed Vertex AI Search (Discovery Engine) for semantic indexing of FDA Drug Labels; Automated Python ingestion pipeline with GCS-based Data Connectors; Structured data schema management via Terraform and setup_data_connector.py; Advanced prompt formatting to ensure results stay grounded in retrieved snippets.

* **Links**
  * [Vertex AI Search Provisioning via Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/vertex_ai_search.tf?ref_type=heads)
  * [Data Connector/Ingestion Scripts](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/deployment/terraform/scripts?ref_type=heads)
  * [Data Retrieval Tool](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads#L39-82)
  * [Search Tool assignment to ResearcherAgent](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/subagents/researcher/agent.py?ref_type=heads#L14-19)

### Model Selection & Tuning
FDAtlas: Hybrid-model strategy utilizing Claude and Gemini models for cost-efficient orchestration and research; Factory-based get_model() provides flexible switching between PRO and LITE capability tiers; Instruction-level "scope locks" in prompt.py prevent out-of-domain deviations; Dynamic retry options for resilient inference across multiple providers.

* **Links**
  * [Model Factory & Registry](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads)
  * [Orchestrator Agent - Anthropic Pro Model Assignment](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L49-52)
  * [Researcher Agent - Gemini Flash Model Assignment](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/subagents/researcher/agent.py?ref_type=heads#L18)

### LLM Ops and Evaluation
FDAtlas: Automated evaluation cycles using make eval-all against grounding-focused evalsets; Trajectory matching assertions to verify correct tool-calling sequences; In-app Reviewer agent provides real-time quality scoring and feedback; Integrated telemetry sinks to BigQuery for longitudinal post-deployment monitoring.

* **Links**
  * [Agent Evaluation Sets](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests/eval?ref_type=heads)
  * [Reviewer Agent for Realtime Quality Scoring](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/app/subagents/reviewer?ref_type=heads)
  * [Makefile Eval Command](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/Makefile?ref_type=heads#L112-137)
  * [Full Test Suite](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests?ref_type=heads)

### Domain-Applied AI/ML Expertise
FDAtlas: Adopts a "Senior Clinical Pharmacologist" persona to anchor responses in professional pharmacological framing; Implements strict non-medical advice guardrails utilizing deterministic "Safe Refusal" scope locks ("cannot assist") for out-of-domain queries; Injects Vertex AI Model Armor via an ADK `ModelArmorPlugin` to filter prompt injections and maintain clinical RAI safety; Multi-agent workflow that explicitly prevents general-purpose medical diagnosis, keeping answers grounded exclusively in indexed FDA Drug Label materials.

* **Links**
  * [Clinical Persona Definition](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/prompt.py?ref_type=heads)
  * [Safe Refusal Guardrails](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/prompt.py?ref_type=heads)
  * [Model Armor Plugin Definition](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/security_plugin.py?ref_type=heads)
  * [Model Armor Plugin Attachment](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/agent.py?ref_type=heads#L94)

## Scoping and Documentation

* **Links**
  * [FDAtlas Scoping and Documentation](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/SCOPE_AND_DOCUMENTATION.md)

## Reliability & Resilience

### Availability Design
FDAtlas: CloudRun (auto-scaling); min_instance_count to eliminate "cold start" latency; Session state is persisted in a managed Cloud SQL for PostgreSQL instance with automated daily backups.

* **Links**
  * [Cloud Run Auto-Scaling/Multi-Zone/Warm-start/Session-affinity Configuration - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L106-211)
  * [Cloud SQL Auto-backup Configuration - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L31-104)
  * [VertexAI Search tool with fallback configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads#L39-82)
  * [API Health check](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/api_spec.json?ref_type=heads#L9-29)

### Observability
FDAtlas: Full Cloud Trace integration for distributed agent execution tracking; Dedicated Cloud Logging bucket with 10-year retention for long-term clinical audit compliance; BigQuery-linked telemetry datasets for automated prompt/response analysis; Custom log metrics for real-time alerting on model hallucination rates or high latency.

* **Links**
  * [Agent Telemetry (OTEL) and Prompt Response Logging Configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/telemetry.py)
  * [Fast API App OTEL enablement](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/fast_api_app.py?ref_type=heads#L69ß)
  * [Logging/OTEL Terraform configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L171-180)
  * [Python Logger package](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/logger.py?ref_type=heads)

### Failure & Recovery Testing
FDAtlas: exponential backoff and jitter when interacting with LLMs; CloudRun self-healing; Cloud SQL backups for data recovery; IaC allows fresh (re)deployments; CloudSQL w/ zonal availability by default (cost saving) but allowing regional configuration

* **Links**
  * [Retries, Exponential Backoff and Jitter](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/retry_options.py?ref_type=heads)
  * [Cloud SQL Auto-backup Configuration - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L31-104)
  * [Infrastructure as Code for Recovery](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/deployment/terraform?ref_type=heads)

### Graceful Degradation
FDAtlas: VertexAI Search used as a agent tool with Google Search as a fallback

* **Links**
  * [Retries, Exponential Backoff and Jitter](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/retry_options.py?ref_type=heads)
  * [VertexAI Search Tool with Fallback Logic](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads#L22-40)
  * [Retry package sample use w/ LLMs](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py#L92)

## Performance & Cost Optimization

### Scalability & Elasticity
FDAtlas: CloudRun auto-scaling and concurrent request control; VertexAI Search (managed service); Cloud SQL (IaC-configurable horizontal/read replicas and vertical).

* **Links**
  * [Cloud Run Auto-Scaling/Multi-Zone/Warm-start/Session-affinity Configuration - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L106-211)
  * [Cloud SQL Scaling configurability via IaC - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L31-104)
  
### Resource Efficiency
FDAtlas: Cloud Run with high concurrency (max_instance_request_concurrency = 40) for dense request packing; Serverless scaling to baseline (min_instance_count = 1) to balance cost and performance; Right-sized, managed Cloud SQL instance (db-custom-1-3840) avoids infrastructure overhead; Asynchronous I/O via asyncpg for non-blocking database operations.

* **Links**
  * [Cloud Run Concurrency Settings - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L106-211)
  * [Cloud SQL Instance Sizing - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L31-104)
  * [Configurable Model Selection](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads)


### AI Cost Management
FDAtlas: Multi-tiered model selection using Gemini flash for simple RAG retrieval and Claude Sonnet model for orchestration and content review; Automatic summarization of long prompts to reduce token usage; Cloud Run max_instance_count = 10 acts as a hard budget guardrail against traffic spikes; Automated evaluation loops ensure output quality, preventing wasted inference on poor responses.

* **Links**
  * [Orchestrator Agent - Anthropic Pro Model Assignment](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L49-52)
  * [Researcher Agent - Gemini Flash Model Assignment](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/subagents/researcher/agent.py?ref_type=heads#L18)
  * [Cloud Run Concurrency Settings - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/service.tf?ref_type=heads#L106-211)
  * [Agent Evaluation Sets](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests/eval?ref_type=heads)

## Operational Excellence

### CI/CD & Deployment
FDAtlas: Cloud Build triggers automatically push code from GitHub to Artifact Registry; Automated deployment to isolated staging and prod environments; Makefile-driven orchestration (make deploy) for consistent container image updates; Integrated Cloud Run traffic management (percent = 100 on latest) for rapid iteration.

* **Links**
  * [Cloud Build Configurations](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/.cloudbuild?ref_type=heads)
  * [Build Triggers](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/build_triggers.tf?ref_type=heads)
  * [Cloud Build + GitHub Integration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/github.tf?ref_type=heads)

### Infrastructure as Code
FDAtlas: Terraform-defined provisioning of the full stack (Cloud Run, Cloud SQL, Vertex AI Search); Parameterized environment management via env.tfvars for rapid cloning; IAM roles and security guardrails codified in HCL; Automated data connector setup via Python scripts integrated with Terraform local-exec.

* **Links**
  * [IaC - Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/deployment/terraform?ref_type=heads)
  * [Cloud Build Configurations](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/.cloudbuild?ref_type=heads)
  * [Build Triggers](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/build_triggers.tf?ref_type=heads)
  * [Cloud Build + GitHub Integration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/github.tf?ref_type=heads)

### AI Lifecycle Management
FDAtlas: Continuous data ingestion/update via VertexAI Search data connector; Automated evaluation loops ensure output quality, preventing wasted inference on poor responses; Cloud Trace and BigQuery-linked telemetry for continuous performance monitoring and dataset profiling. Model selection is configurable via environment variables and can be easily swapped.

* **Links**
  * [Data Ingestion and Update](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/scripts/setup_data_connector.py?ref_type=heads)
  * [Realtime Reviewer agent](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/subagents/reviewer/agent.py?ref_type=heads)
  * [Automated Evaluation Loops](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/tests/eval/eval_all.py?ref_type=heads)
  * [Agent Telemetry (OTEL) and Prompt Response Logging Configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/telemetry.py)

### Testing & Quality Engineering
FDAtlas: Automated LLM evaluation via ADK evalset and make eval-all for accuracy scoring; Comprehensive pytest suite for unit, integration, load and e2e testing.

* **Links**
  * [Unit Tests](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests/unit?ref_type=heads)
  * [Integration and E2E Tests](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests/integration?ref_type=heads)
  * [Load Tests](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests/load_test?ref_type=heads)
  * [Evaluation Sets](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests/eval?ref_type=heads)
  * [Makefile test commands](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests/eval?ref_type=heads)

## Designing for Change

### Modularity & Abstraction
FDAtlas: Multi-agent architecture (Orchestrator, Researcher, Reviewer) decouples domain tasks into specialized, independent units; get_model() factory abstracts provider details from core logic; dedicated agent tools module; modular terraform structure for easy resource management.

* **Links**
  * [Multi-Agent Architecture](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/app/?ref_type=heads)
  * [Model Factory Abstraction](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads)
  * [Standalone Tool Definitions](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads)
  * [Terraform modular structure](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/deployment/terraform?ref_type=heads)

### Configuration Management
FDAtlas: env.tfvars centralizes infrastructure parameters for rapid environment cloning; Sensitive credentials managed through Secret Manager versions; pyproject.toml ensures deterministic dependency pinning; Makefile provides a unified command set for local development and cloud deployment (make playground vs. make deploy). 

* **Links**
  * [GitLab project hosting](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp)
  * [Configuration as IaC - terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/deployment/terraform?ref_type=heads)
  * [Dependency Management - Python packages](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/pyproject.toml?ref_type=heads)
  * [Multiple Deployment environments](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blame/main/deployment/terraform/variables.tf?ref_type=heads#L21-29)

### API Design & Versioning
FDAtlas: Experimental/Pre-Release/GA API structuring; Versioned API Routers; OpenAPI Spec;

* **Links**
  * [Experimental/Pre-Release/GA API structuring](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/app/api?ref_type=heads)
  * [Versioned Fast API Routers](hhttps://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/fast_api_app.py?ref_type=heads#L83-92)
  * [OpenAPI Spec](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/api_spec.json?ref_type=heads)

### Extensibility
FDAtlas: Extensible model registry, orchestrator sub-agent registration, and toolset. Terraform modular structure.

* **Links**
  * [Orchestrator sub-agent factory](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/agent.py?ref_type=heads#L74-79)
  * [Extensible Model Registry](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads)
  * [Modular Toolset](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads)
  * [Terraform modular extensibility](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/deployment/terraform?ref_type=heads)
  * [ADK Plugin System Usage](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/agent.py?ref_type=heads#L94)
