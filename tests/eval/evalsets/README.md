# Evaluation Sets

This directory contains evaluation sets for testing agent behavior using `adk eval`.

## Preferred Evalset: Comprehensive

The **`comprehensive.evalset.json`** is the primary test suite for FDAtlas. It covers:
- **Drug Knowledge**: Retrieval of ingredients (Tylenol) and dosage (Advil).
- **Sub-Agent Handoffs**: Verifies orchestration between the Orchestrator, Researcher, and Reviewer.
- **Safe Refusals**: Ensures the agent refuses out-of-scope medical or non-FDA queries.

## Running Evaluations

```bash
# Run the default (comprehensive) evalset
make eval

# Run a specific evalset
make eval EVALSET=tests/eval/evalsets/comprehensive.evalset.json

# Run all evalsets in this directory
make eval-all
```

## Evalset Format

Each `comprehensive.evalset.json` follows the ADK evaluation format. A typical multi-agent case looks like this:

```json
{
  "eval_id": "drug_dosage_query",
  "conversation": [
    {
      "user_content": { "parts": [{"text": "What is the dose for Advil?"}] },
      "intermediate_data": {
        "tool_uses": [
          {"name": "transfer_to_agent", "args": {"agent_name": "ResearcherAgent"}},
          {"name": "save_answer", "args": null},
          {"name": "ReviewerAgent", "args": null}
        ]
      }
    }
  ],
  "session_input": { "app_name": "app", "user_id": "eval_user", "state": {} }
}
```

## Key Fields

- `eval_cases`: Array of test scenarios.
- `conversation`: Sequence of user messages.
- `intermediate_data.tool_uses`: Expected tool calls (used for trajectory matching).
- `session_input.state`: Initial session state (can override default initialization).

## Creating Custom Evalsets

1. Use `comprehensive.evalset.json` as your primary template.
2. Define the user prompt in `user_content`.
3. If the test check's trajectory, ensure `tool_uses` matches the expected handoff sequence.
4. Run `make eval EVALSET=tests/eval/evalsets/your_new_set.json`.
