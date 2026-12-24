# AciteCreatives AI Roundtable

**A Multi-Agent AI Business Intelligence and Decision-Support Platform for Indian MSMEs.**

## Vision

AciteCreatives AI Roundtable brings specialised AI agents together to research, analyse, challenge assumptions and deliberate on business challenges before producing structured insights and recommendations.

The platform is designed for Indian MSMEs, entrepreneurs and business professionals.

Its objective is to move beyond conventional single-LLM interactions towards a collaborative system of autonomous, dynamic AI agents.

## Three-Tier Service Model

| Tier | Service | Description |
|---|---|---|
| T1 — Discover | Public Roundtables | Paid access to scheduled public AI discussions on business opportunities and industry challenges. |
| T2 — Showcase | Sponsored Roundtables | Public, sponsored discussions featuring a member's business or project as a relevant industry case study. |
| T3 — Decide | Private Roundtables | Commissioned, private AI deliberations focused on an individual client's business challenge or decision. |

T3 also offers optional paid interactive participation and a Comprehensive Business Strategy Package.

## Core AI Architecture

Four permanent core agents form the foundation:

- **Strategy Agent:** Evaluates business opportunities and strategic options.
- **Research Agent:** Investigates relevant information, market context and supporting evidence.
- **Critic Agent:** Challenges assumptions, identifies contradictions and evaluates risks.
- **Synthesizer Agent:** Consolidates deliberation into structured outcomes.

Industry-specific specialist agents can be added dynamically according to the topic and business context.

### Autonomous Agent Vision

Each agent is intended to operate as a dynamic software unit with:

- A specialised role and responsibility.
- LLM connectivity through a provider-neutral interface.
- Contextual memory.
- Dynamic runtime-generated contributions.
- Structured communication with other agents.
- Ability to respond to challenges and new findings.
- Adaptive participation across deliberation rounds.

The Roundtable Orchestrator acts as the Agent Manager, coordinating agent communication, execution, contextual information and overall discussion progress.

These capabilities define the intended production architecture. The current prototype implements role-based agents and initial LLM-driven orchestration. Full autonomy, persistent memory and adaptive multi-round collaboration remain development requirements.

## Evidence and Research Principles

- Distinguish verified facts from AI-generated hypotheses.
- Identify claims requiring further validation.
- Preserve source references and evidence provenance.
- Attribute external research sources.
- Avoid presenting unsupported assumptions as established facts.

## Current Prototype Status

An initial Python backend prototype has been developed.

**Implemented:**

- FastAPI backend and roundtable execution API.
- Four core agent classes.
- Structured Pydantic input and output models.
- Provider-neutral LLM integration.
- Mock and Gemini LLM providers.
- Basic evidence classification and validation.
- Initial agent orchestration.
- Automated pytest test suite.

**Still under development:**

- Autonomous multi-round agent deliberation.
- Persistent contextual and agent-specific memory.
- Dynamic inter-agent communication and adaptive decision-making.
- Live external research and source verification.
- Production database and persistence.
- Authentication and user management integration.
- Roundtable frontend and dashboards.
- T1, T2 and T3 commercial workflows.
- Payments, scheduling and booking.
- Audio personas, live presentation and recording.
- Administration dashboard and production deployment.

The current repository contains a working backend prototype and product specifications, not a completed production platform.

## Production Integration Architecture

AciteCreatives AI Roundtable is intended to become an integrated service within the existing AciteCreatives website and application at [www.acitecreatives.com](https://www.acitecreatives.com/).

The integration approach is based on the existing application architecture:

- **Existing frontend:** Angular 19.
- **Frontend architecture:** Angular standalone components.
- **Frontend styling baseline:** Tailwind CSS v4.
- **Existing service communication:** Angular communicates with Google Cloud Run services using JSON-based requests and responses.
- **Roundtable integration:** A new menu entry and associated application functionality within the existing Angular application.
- **AI backend:** Python and FastAPI services for agent execution and orchestration, deployed behind Google Cloud Run.
- **API communication:** JSON-based REST interfaces between the Angular application and backend services.

The Roundtable is not intended to be developed as an independent frontend application by default. It should integrate with the existing AciteCreatives application while preserving its current functionality.

Existing Firebase and Google Cloud infrastructure may be reused where appropriate. Specific services, data responsibilities and integration requirements will be confirmed during engineering implementation.

The architecture distinguishes the existing production application, the current Roundtable backend prototype and the planned production integration.

## Technology Stack

| Component | Technology | Status |
|---|---|---|
| Existing production frontend | Angular 19 | Existing |
| Frontend architecture | Angular standalone | Existing baseline |
| Frontend styling | Tailwind CSS v4 | Roundtable baseline |
| Frontend/backend communication | REST APIs, JSON | Existing integration pattern |
| Existing backend services | Google Cloud Run | Existing |
| Roundtable AI backend | Python, FastAPI | Prototype implemented |
| AI orchestration | Modular multi-agent architecture | Initial implementation |
| Data validation | Pydantic | Implemented |
| LLM integration | Provider-neutral interface | Implemented |
| Initial LLM providers | Mock, Google Gemini | Implemented |
| Agent memory | Contextual memory architecture | Planned |
| Testing | Pytest | Implemented |
| Authentication integration | Existing Firebase infrastructure, subject to review | Planned |
| Persistence | Firestore or other approved storage | Planned |
| Roundtable service deployment | Google Cloud Run | Planned |
| Existing frontend hosting | Existing AciteCreatives hosting infrastructure | Existing |

The Roundtable frontend is intended to extend the existing Angular 19 application rather than introduce a separate frontend deployment. Python-based AI services will integrate through the existing Cloud Run service-call pattern.

Final production service boundaries and infrastructure decisions remain subject to engineering review.

## Project Documentation

The repository includes the following development specifications:

| Document | Description |
|---|---|
| [ROADMAP.md](ROADMAP.md) | Development roadmap |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Proposed system architecture |
| [AGENT_PROTOCOL.md](AGENT_PROTOCOL.md) | Agent roles and communication protocol |
| [PRODUCT_REQUIREMENTS.md](PRODUCT_REQUIREMENTS.md) | Detailed T1, T2 and T3 requirements |
| [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) | Measurable acceptance criteria |
| [ALIGNERR_HANDOFF.md](ALIGNERR_HANDOFF.md) | Engineering handoff and development scope |

## Local Development

### 1. Clone the repository

```bash
git clone https://github.com/amitabhisgood/acitecreatives-ai-roundtable.git
cd acitecreatives-ai-roundtable
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Run automated tests

```powershell
$env:LLM_PROVIDER = "mock"
python -m pytest -v
```

### 5. Start the API

```bash
uvicorn backend.app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## Long-Term Objective

Build an extensible AI collaboration platform that brings autonomous, specialised agents together in structured, evidence-aware deliberations to support better business decisions.

---

**Project:** AciteCreatives AI Roundtable  
**Organisation:** AciteCreatives  
**Repository:** https://github.com/amitabhisgood/acitecreatives-ai-roundtable  
**Production website:** https://www.acitecreatives.com/