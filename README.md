# AciteCreatives AI Roundtable

**A Multi-Agent AI Business Intelligence and Decision-Support Platform for Indian MSMEs.**

## Vision

AciteCreatives AI Roundtable brings specialised AI agents together to research, analyse, challenge assumptions and deliberate on business challenges before producing structured insights and recommendations.

The platform is designed for Indian MSMEs, entrepreneurs and business professionals.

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

The intended architecture supports multi-round deliberation, shared context, evidence attribution and structured synthesis.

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
- Complete multi-round agent deliberation.
- Live external research and source verification.
- Production database and persistence.
- Authentication and user management.
- T1, T2 and T3 commercial workflows.
- Payments, scheduling and booking.
- Audio personas, live presentation and recording.
- Administration dashboard and production deployment.

The current repository contains a working prototype and product specifications, not a completed production platform.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI orchestration | Modular multi-agent architecture |
| Data validation | Pydantic |
| LLM integration | Provider-neutral interface, Gemini provider |
| Testing | Pytest |
| Planned frontend | Angular, Tailwind CSS |
| Planned authentication and persistence | Firebase |
| Planned deployment | Google Cloud Run |

The final production architecture and infrastructure remain subject to engineering review.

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

Build an extensible AI collaboration platform that brings specialised agents together in structured, evidence-aware deliberations to support better business decisions.

---

**Project:** AciteCreatives AI Roundtable  
**Organisation:** AciteCreatives  
**Repository:** https://github.com/amitabhisgood/acitecreatives-ai-roundtable