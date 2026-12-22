# Agent Communication and Orchestration Protocol

## 1. Purpose

Define a consistent protocol for communication, execution, and collaboration between AI agents within AciteCreatives AI Roundtable.

## 2. Agent Roles

- **Orchestrator:** Controls execution and coordinates agents.
- **Specialist:** Analyses the assigned business question.
- **Critic:** Reviews contributions, identifies gaps and challenges assumptions.
- **Synthesizer:** Produces the consolidated response.

## 3. Standard Agent Input

Every agent receives a structured context containing:

- Roundtable ID
- Session ID
- Business profile
- Discussion topic
- Relevant conversation history
- Assigned task
- Output requirements

## 4. Standard Agent Output

Every agent must return:

- Agent ID and role
- Assigned task
- Key findings
- Supporting reasoning
- Assumptions
- Identified risks or limitations
- Recommendations
- Execution status

## 5. Execution Protocol

1. Orchestrator receives and validates the request.
2. Orchestrator selects appropriate specialist agents.
3. Agents receive their assigned tasks and shared context.
4. Agents produce structured responses.
5. Orchestrator collects and evaluates responses.
6. Critic reviews the findings.
7. Orchestrator requests additional analysis when necessary.
8. Synthesizer generates the final report.

## 6. Collaboration Rules

- Agents must remain within their assigned responsibilities.
- Agents must distinguish known information from assumptions.
- Agents must not fabricate research findings.
- Conflicting recommendations must be surfaced, not silently discarded.
- Agent outputs must be traceable to their originating agents.
- The orchestrator controls execution and completion.

## 7. Error Handling

- Failed agent execution must be recorded.
- Configurable retry limits must prevent endless execution.
- Partial results should be preserved.
- The orchestrator must report incomplete sessions clearly.

## 8. Future Extensions

- Agent-to-agent message exchange.
- Multi-round deliberation.
- Dynamic agent selection.
- Agent performance evaluation.
- Human intervention and approval checkpoints.
