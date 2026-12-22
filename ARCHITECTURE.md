# AciteCreatives AI Roundtable – System Architecture

## 1. Architecture Overview

AciteCreatives AI Roundtable is a modular, multi-agent AI orchestration platform designed to facilitate structured business discussions and decision support for Indian MSMEs.

The system uses a central orchestrator to coordinate specialised AI agents, manage discussion context, and produce consolidated outcomes.

## 2. High-Level Components

### 2.1 Roundtable Orchestrator
- Receives roundtable requests.
- Identifies the roundtable tier and business context.
- Selects relevant specialist agents.
- Manages agent execution and discussion sequence.
- Collects and validates agent responses.
- Coordinates final synthesis.

### 2.2 Specialist Agents

| Agent | Responsibility |
|---|---|
| Strategy Agent | Business strategy and growth opportunities |
| Research Agent | Market and industry research |
| Marketing Agent | Customer acquisition and positioning |
| Finance Agent | Financial analysis and business economics |
| Technology Agent | Technology and automation opportunities |
| Critic Agent | Challenges assumptions and identifies gaps |
| Synthesizer Agent | Consolidates findings into actionable outcomes |

### 2.3 Human Interface
- Accepts MSME questions and discussion topics.
- Supports participant contributions.
- Presents discussion summaries and final reports.

### 2.4 Context and Persistence Layer
- Maintains roundtable sessions.
- Stores business context and discussion history.
- Tracks agent contributions and final outputs.

### 2.5 LLM Integration Layer
- Provides a provider-neutral interface for language models.
- Separates model integration from agent business logic.
- Supports future model-provider changes.

## 3. Roundtable Execution Flow

1. MSME submits a business topic or challenge.
2. Orchestrator identifies the service tier and context.
3. Relevant specialist agents are selected.
4. Agents independently analyse the topic.
5. Agent contributions are shared for further discussion.
6. Critic Agent evaluates assumptions and identifies gaps.
7. Orchestrator coordinates any required additional analysis.
8. Synthesizer Agent prepares the consolidated outcome.
9. Final report is presented to the participants.
10. Session and outputs are persisted.

## 4. Service Tiers

### T1 – Discover
Public, general discussions about MSME sectors and industry challenges.

### T2 – Showcase
Public discussions based on topics submitted by registered MSMEs, including business promotion.

### T3 – Decide
Private, business-specific discussions involving an MSME team and relevant specialist agents.

## 5. Proposed Technology Stack

| Layer | Technology |
|---|---|
| Backend and orchestration | Python, FastAPI |
| Frontend | Angular, Tailwind CSS |
| Authentication and persistence | Firebase |
| AI integration | Provider-neutral LLM adapter |
| Testing | Pytest |
| Deployment | Google Cloud Run |

## 6. Design Principles

- Modular and extensible agent architecture.
- Separation of orchestration and agent responsibilities.
- Provider-independent LLM integration.
- Traceable agent contributions.
- Structured outputs.
- Configurable agent selection.
- Secure separation of public and private roundtables.
- Testable components and APIs.

## 7. Initial MVP Scope

The first implementation will demonstrate:

1. A working Roundtable Orchestrator.
2. At least two collaborating specialist agents.
3. Shared discussion context.
4. A structured final synthesis.
5. FastAPI endpoints for initiating and retrieving roundtables.
6. Automated tests for orchestration and agent execution.

## 8. Future Enhancements

- Dynamic agent discovery and selection.
- Multi-round agent discussions.
- Human participation during discussions.
- Business-specific knowledge integration.
- Agent performance evaluation.
- Usage metering and subscription management.
- Public and private roundtable management.
