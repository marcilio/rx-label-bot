## AI/ML Engineering

### Agentic & Multi-Agent Systems
FDAtlas: ADK multi-agent orchestration using a centralized OrchestratorAgent for task delegation; Specialized ResearcherAgent for domain-specific information retrieval; ReviewerAgent for independent clinical quality control; Persistent agent state management using an asynchronous PostgreSQL-backed session service.

* **Links**
  * [Orchestrator Agent Definition](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/agent.py?ref_type=heads#L21-25)
  * [Multi-Agent Assembly](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L48-53)
  * [Specialized Sub-Agents](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/app/subagents?ref_type=heads)
  * [Async Session Service](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/services/session_service.py?ref_type=heads#L94-100)

### Retrieval & Data Engineering (RAG)
FDAtlas: Managed Vertex AI Search (Discovery Engine) for semantic indexing of FDA Drug Labels; Automated Python ingestion pipeline with GCS-based Data Connectors; Structured data schema management via Terraform and setup_data_connector.py; Advanced prompt formatting to ensure results stay grounded in retrieved snippets.

* **Links**
  * [Vertex AI Search Tool](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads#L22-31)
  * [Data Connector Terraform](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/data_connector.tf?ref_type=heads)
  * [Data Ingestion Script](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/scripts/setup_data_connector.py?ref_type=heads)
  * [Grounding Prompt Template](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/prompts.py?ref_type=heads#L11-25)

### Model Selection & Tuning
FDAtlas: Hybrid-model strategy utilizing Claude Sonnet for complex orchestration and Gemini 1.5 Flash for cost-efficient research; Factory-based get_model() provides flexible switching between PRO and LITE capability tiers; Instruction-level "scope locks" in prompt.py prevent out-of-domain deviations; Dynamic retry options for resilient inference across multiple providers.

* **Links**
  * [Model Factory & Registry](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads#L25-50)
  * [Dynamic Retry Configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/retry_options.py?ref_type=heads#L17-24)
  * [Prompt-based "Scope Locks"](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/prompts.py?ref_type=heads#L27-51)
  * [Model Assignment to Agents](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L49-52)

### LLM Ops and Evaluation
FDAtlas: Automated evaluation cycles using make eval-all against comprehensive grounding-focused evalsets; Trajectory matching assertions to verify correct tool-calling sequences; In-app Reviewer agent provides real-time quality scoring and feedback; Integrated telemetry sinks to BigQuery for longitudinal post-deployment monitoring.

* **Links**
  * [Evaluation Sets](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/evalsets?ref_type=heads)
  * [Makefile Eval Command](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/Makefile?ref_type=heads#L36-39)
  * [Reviewer Agent for Quality Scoring](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/subagents/reviewer/agent.py?ref_type=heads#L15-22)
  * [BigQuery Telemetry Service](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/services/telemetry_service.py?ref_type=heads)

### Domain-Applied AI/ML Expertise
FDAtlas: Adopts a "Senior Clinical Pharmacologist" persona to anchor responses in professional pharmacological framing; Implements strict non-medical advice guardrails utilizing deterministic "Safe Refusal" scope locks ("cannot assist") for out-of-domain queries; Injects Vertex AI Model Armor via an ADK `ModelArmorPlugin` to filter prompt injections and maintain clinical RAI safety; Multi-agent workflow that explicitly prevents general-purpose medical diagnosis, keeping answers grounded exclusively in indexed FDA Drug Label materials.

* **Links**
  * [Clinical Persona Definition](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/prompts.py?ref_type=heads#L11-15)
  * [Safe Refusal Guardrails](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/prompts.py?ref_type=heads#L43-51)
  * [Model Armor Plugin Integration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L28-32)
  * [Grounding in FDA Materials](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads#L22-31)

## Scoping and Documentation

Include the full link: https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/{folder_or_file}?ref_type=heads

* **Links**
  * [Problem Definition](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/SCOPE_AND_DOCUMENTATION.md#problem-definition)
  * [Proposed Solution](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/SCOPE_AND_DOCUMENTATION.md#proposed-solution)
  * [Technical Scope & Constraints](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/SCOPE_AND_DOCUMENTATION.md#technical-scope--constraints)
  * [Stakeholder Alignment & Success Criteria](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/SCOPE_AND_DOCUMENTATION.md#stakeholder-alignment--success-criteria)
  * [System Design Artifacts](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/SCOPE_AND_DOCUMENTATION.md#system-design-artifacts)
  * [Decision Records](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/SCOPE_AND_DOCUMENTATION.md#decision-records)
  * [Operational Documentation](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/SCOPE_AND_DOCUMENTATION.md#operational-documentation)

## Reliability & Resilience

### Availability Design
FDAtlas: CloudRun (auto-scaling); min_instance_count to eliminate "cold start" latency; Session state is persisted in a managed Cloud SQL for PostgreSQL instance with automated daily backups.

* **Links**
  * [Cloud Run Configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L104-123)
  * [Cloud SQL Configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L125-144)
  * [Automated Backups](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L139-141)

### Observability
FDAtlas: Full Cloud Trace integration for distributed agent execution tracking; Dedicated Cloud Logging bucket with 10-year retention for long-term clinical audit compliance; BigQuery-linked telemetry datasets for automated prompt/response analysis; Custom log metrics for real-time alerting on model hallucination rates or high latency.

* **Links**
  * [Cloud Trace Initialization](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L24-26)
  * [BigQuery Telemetry Sink](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/services/telemetry_service.py?ref_type=heads#L33-51)
  * [Terraform Logging Resources](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L146-162)

### Failure & Recovery Testing
FDAtlas: exponential backoff and jitter when interacting with LLMs; CloudRun self-healing; Cloud SQL backups for data recovery; IaC allows fresh (re)deployments; CloudSQL w/ zonal availability by default (cost saving) but allowing regional configuration

* **Links**
  * [Exponential Backoff for LLMs](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/retry_options.py?ref_type=heads#L17-24)
  * [Cloud SQL Backup Strategy](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L139-141)
  * [Infrastructure as Code for Recovery](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/deployment/terraform?ref_type=heads)

### Graceful Degradation
FDAtlas: VertexAI Search used as a agent tool with Google Search as a fallback

* **Links**
  * [Tool with Fallback Logic](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads#L22-40)

## Performance & Cost Optimization

### Scalability & Elasticity
FDAtlas: CloudRun auto-scaling and concurrent request control; VertexAI Search (managed service); Cloud SQL (horizontal/read replicas and vertical).

* **Links**
  * [Cloud Run Autoscaling Settings](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L115-116)
  * [Managed Vertex AI Search](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/data_connector.tf?ref_type=heads#L20-31)
  * [Cloud SQL Instance Configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L134-138)

### Resource Efficiency
FDAtlas: Cloud Run with high concurrency (max_instance_request_concurrency = 40) for dense request packing; Serverless scaling to baseline (min_instance_count = 1) to balance cost and performance; Right-sized, managed Cloud SQL instance (db-custom-1-3840) avoids infrastructure overhead; Asynchronous I/O via asyncpg for non-blocking database operations.

* **Links**
  * [Cloud Run Concurrency Settings](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L117)
  * [Cloud SQL Instance Sizing](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L135)
  * [Asynchronous DB Driver](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/pyproject.toml?ref_type=heads#L41)
  * [Async DB Session Management](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/services/session_service.py?ref_type=heads#L94-100)

### AI Cost Management
FDAtlas: Multi-tiered model selection using Gemini 3 Flash (LITE) for high-volume research and Claude Sonnet (PRO) for orchestration; RAG-based retrieval via Vertex AI Search minimizes total context tokens sent to LLMs; Cloud Run max_instance_count = 10 acts as a hard budget guardrail against traffic spikes; Automated evaluation loops ensure output quality, preventing wasted inference on poor responses.

* **Links**
  * [Tiered Model Selection](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads#L25-50)
  * [RAG Implementation](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads#L22-31)
  * [Budget Guardrail (max_instances)](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L116)
  * [Quality Evaluation via Evalsets](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/evalsets?ref_type=heads)

## Operational Excellence

### CI/CD & Deployment
FDAtlas: Cloud Build triggers automatically push code from GitHub to Artifact Registry; Automated deployment to isolated staging and prod environments; Makefile-driven orchestration (make deploy) for consistent container image updates; Integrated Cloud Run traffic management (percent = 100 on latest) for rapid iteration.

* **Links**
  * [Cloud Build Pipeline](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/cloudbuild.yaml?ref_type=heads)
  * [Makefile Deployment Commands](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/Makefile?ref_type=heads#L41-49)
  * [Cloud Run Traffic Management](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L119-122)
  * [Artifact Registry Integration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L112)

### Infrastructure as Code
FDAtlas: Terraform-defined provisioning of the full stack (Cloud Run, Cloud SQL, Vertex AI Search); Parameterized environment management via env.tfvars for rapid cloning; IAM roles and security guardrails codified in HCL; Automated data connector setup via Python scripts integrated with Terraform local-exec.

* **Links**
  * [Terraform Root Module](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/deployment/terraform?ref_type=heads)
  * [IAM Configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/iam.tf?ref_type=heads)
  * [Parameterized Environments (tfvars)](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/terraform.tfvars.example?ref_type=heads)
  * [Scripted Data Connector Setup](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/data_connector.tf?ref_type=heads#L33-40)

### AI Lifecycle Management
FDAtlas: ADK-driven multi-agent orchestration for structured task delegation; Automated Vertex AI Search ingestion pipeline with configurable sync intervals; LLMRegistry in models.py enables seamless swapping and versioning of model providers; BigQuery-linked telemetry logs for longitudinal performance monitoring and dataset profiling.

* **Links**
  * [ADK Multi-Agent Implementation](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L48-53)
  * [Data Ingestion Pipeline](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/scripts/setup_data_connector.py?ref_type=heads)
  * [LLM Registry for Model Swapping](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads#L25-39)
  * [Telemetry for Monitoring](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/services/telemetry_service.py?ref_type=heads)

### Testing & Quality Engineering
FDAtlas: Automated LLM evaluation via ADK evalset and make eval-all for accuracy scoring; Comprehensive pytest suite for unit and multi-agent integration testing; Static code analysis using ruff, ty, and codespell integrated into the dev cycle; Rubric-based grounding checks (Hallucinations V1) to ensure factual drug label compliance.

* **Links**
  * [Automated Evaluation Suite](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/evalsets?ref_type=heads)
  * [Unit & Integration Tests](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/tests?ref_type=heads)
  * [Static Analysis Configuration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/pyproject.toml?ref_type=heads#L54-76)
  * [Rubric-based Groundedness Check](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/evalsets/groundedness.json?ref_type=heads#L25-30)

## Designing for Change

### Modularity & Abstraction
FDAtlas: Multi-agent architecture (Orchestrator, Researcher, Reviewer) decouples domain tasks into specialized, independent units; get_model() factory abstracts provider details from core logic; ADK's standard App and Agent
base classes provide a common backbone; Domain-specific tools are implemented as standalone, injectable functions.

* **Links**
  * [Multi-Agent Architecture](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/tree/main/app/subagents?ref_type=heads)
  * [Model Factory Abstraction](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads#L41-50)
  * [Standalone Tool Definitions](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads)
  * [Base Agent Abstraction Usage](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/agent.py?ref_type=heads#L21)

### Configuration Management
FDAtlas: env.tfvars centralizes infrastructure parameters for rapid environment cloning; Sensitive credentials managed through Secret Manager versions; pyproject.toml ensures deterministic dependency pinning; Makefile provides a unified command set for local development and cloud deployment (make playground vs. make deploy). 

* **Links**
  * [Infrastructure Configuration (tfvars)](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/terraform.tfvars.example?ref_type=heads)
  * [Secret Manager Integration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/deployment/terraform/main.tf?ref_type=heads#L113)
  * [Dependency Management](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/pyproject.toml?ref_type=heads#L25-47)
  * [Makefile for Ops Commands](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/Makefile?ref_type=heads)

### API Design & Versioning
FDAtlas: High-performance asynchronous API powered by FastAPI with auto-generated OpenAPI (Swagger) documentation; Semantic versioning (pyproject.toml) integrated into container labels and build metadata; Version-tagged images in Artifact Registry ensure predictable rollbacks; Standardized OIDC/JWT auth design for secure endpoint access.

* **Links**
  * [Versioned API Routers](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/fast_api_app.py?ref_type=heads#L28-35)
  * [Auto-generated OpenAPI Spec](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/api_spec.json?ref_type=heads)
  * [Project Versioning](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/pyproject.toml?ref_type=heads#L3)
  * [Cloud Build with Version Tagging](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/cloudbuild.yaml?ref_type=heads#L15-19)

### Extensibility
FDAtlas: ADK Plugin system (e.g., ModelArmorPlugin) allows for non-intrusive injection of specialized security or instrumentation logic; LLMRegistry in models.py enables adding new model providers with minimal code changes; Orchestrator sub-agent registration facilitates adding new clinical personas or expert sub-tasks; Modular app/tools.py  structure simplifies connecting the assistant to new external pharmacological databases.

* **Links**
  * [ADK Plugin System Usage](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L28-32)
  * [Extensible Model Registry](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/app_utils/models.py?ref_type=heads#L25-39)
  * [Sub-Agent Registration](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/main.py?ref_type=heads#L48-53)
  * [Modular Toolset](https://gitlab.com/google-cloud-ce/googlers/marciliofm/fdatlas-gcp/-/blob/main/app/tools.py?ref_type=heads)
