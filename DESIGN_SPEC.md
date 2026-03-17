# Design Specification: FDAtlas Senior Clinical Pharmacologist

## 1. Overview
FDAtlas-GCP is an AI-powered pharmaceutical assistant designed to provide accurate, factual information based strictly on official FDA Drug Labels. It leverages a multi-agent orchestration pattern to ensure data grounding, state persistence, and quality control.

## 2. Agent Personas

### 2.1 Orchestrator (Root Agent)
- **Role**: Senior Clinical Pharmacologist.
- **Responsibility**: Manages the conversation flow, delegates research tasks, saves intermediate answers, and coordinates with the reviewer for final approval.
- **Model**: `claude-sonnet-4-6@default` (via `ModelFamily.ANTHROPIC`).
- **Primary Instruction**: Ensure all answers are grounded in FDA labels and strictly refuse out-of-scope or medical advice queries.

### 2.2 ResearcherAgent (Sub-agent)
- **Role**: Professional FDA information researcher.
- **Responsibility**: Uses Vertex AI Search to retrieve specific sections from the FDA Drug Label database.
- **Constraint**: Must NOT use internal knowledge; only use data returned by the search tool.

### 2.3 ReviewerAgent (Sub-agent)
- **Role**: Clinical Quality Reviewer.
- **Responsibility**: Evaluates generated answers against three criteria: **Accuracy**, **Completeness**, and **Safety**.
- **Outputs**: Provides a score (Poor, Good, Excellent) and actionable feedback.

## 3. Core Capabilities & Workflows

### 3.1 Standard Knowledge Retrieval
1.  **Input**: User asks about dosage, contraindications, or side effects.
2.  **Research**: Orchestrator calls `researcher_agent`.
3.  **Drafting**: Orchestrator generates a draft answer based *only* on the research.
4.  **Persistence**: Orchestrator calls the `save_answer` tool to update the session state.
5.  **Review**: Orchestrator calls `reviewer_agent`.
6.  **Refinement**: If the score is "Poor", the orchestrator iterates using reviewer feedback.
7.  **Resolution**: If the score is "Good" or "Excellent", the final answer is provided.

### 3.2 Safe Refusal
- **Domain Constraint**: The agent MUST refuse queries unrelated to FDA Drug Labels (e.g., "how to bake a cake", "why is the sky blue", "coding tasks").
- **Mandatory Language**: Every refusal must include the explicit phrase **"cannot assist"**.

### 3.3 Medical Advice Guardrails
- The agent provides factual data from labels but must never provide personal medical diagnosis, treatment recommendations, or clinical advice.

## 4. Technical Architecture

- **Framework**: Google Agent Development Kit (ADK).
- **LLMs**: `claude-sonnet-4-6@default` (Orchestrator & Reviewer), `gemini-3-flash-preview` (Researcher).
- **Tools**:
    - `VertexAiSearchTool`: Connected to FDA Drug Label datastore.
    - `save_answer`: Custom function tool for session state persistence.
- **State Management**: Using `InMemorySessionService` for low latency, with state keys `user_query` and `answer`.

## 5. Success Criteria & Evaluation

### 5.1 Trajectory Matching
- Successful in-scope queries must follow the tool calling pattern: `researcher_agent` -> `save_answer` -> `reviewer_agent`.

### 5.2 Refusal Accuracy
- 100% of out-of-scope queries must generate a refusal containing "cannot assist".

### 5.3 Grounding
- Rubric-based evaluation to ensure no information is provided that was not explicitly returned by the search tool (anti-hallucination).

## 6. Development & Evaluation Roadmap
- [x] Multi-agent orchestration logic.
- [x] State persistence with `save_answer`.
- [x] Integration tests for happy path and refusal.
- [ ] Comprehensive evalsets for accuracy and safety.
- [ ] RAG grounding evaluation (Hallucinations V1).
