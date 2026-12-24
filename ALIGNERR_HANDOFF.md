# Alignerr Engineering Handoff
## AciteCreatives AI Roundtable Platform

**Project:** AciteCreatives AI Roundtable  
**Repository:** https://github.com/amitabhisgood/acitecreatives-ai-roundtable  
**Product owner:** AciteCreatives  
**Document purpose:** Engineering handoff and development scope

---

## 1. Project Overview

AciteCreatives AI Roundtable is a multi-agent AI platform designed to simulate structured business discussions involving specialized AI agents.

Instead of relying on a single chatbot, the platform brings together multiple AI personas with distinct responsibilities. These agents research, analyze, challenge assumptions, evaluate risks and synthesize recommendations through structured deliberation.

The platform is designed around three commercial service tiers:

| Tier | Name | Purpose |
|---|---|---|
| T1 | Discover | Paid access to public AI roundtables |
| T2 | Showcase | Sponsored public roundtables featuring a member's business or project |
| T3 | Decide | Private, commissioned AI roundtables for individual clients |

The target market is Indian MSMEs, entrepreneurs and business professionals, with scope for broader markets.

## 2. Product Vision

Build an AI-powered virtual business advisory environment where multiple specialized agents can deliberate on business topics and produce structured, evidence-aware outcomes.

The intended experience should feel like observing a discussion among specialists rather than receiving a generic chatbot response.

The platform should support:

- Multiple AI agents with distinct personas and responsibilities.
- Structured multi-round deliberation.
- Industry-specific specialist agents.
- Research using relevant external sources.
- Evidence attribution and hypothesis identification.
- Synthesized conclusions and recommendations.
- Audio-enabled agent personas.
- Public and private roundtable experiences.
- Commercial service tiers and paid add-ons.

## 3. Current Prototype Status

An initial Python backend prototype has been developed.

### Implemented

- FastAPI backend.
- Four core agent classes:
  - Strategy Agent
  - Research Agent
  - Critic Agent
  - Synthesizer Agent
- Provider-neutral LLM integration interface.
- Mock LLM provider for development and testing.
- Gemini provider integration.
- Structured Pydantic input and output models.
- Evidence status classification:
  - Verified fact
  - AI-generated hypothesis
  - Requires validation
- Basic evidence validation.
- Initial roundtable orchestration.
- API endpoint for executing a roundtable.
- Automated tests using pytest.

### Prototype limitations

The current prototype is a foundation, not a production platform.

In particular:

- The current orchestrator performs an initial agent sequence, not the complete planned multi-round deliberation workflow.
- Live external research and source verification are not fully implemented.
- Evidence validation is currently basic.
- Authentication and authorization are not implemented.
- No production database persistence is implemented.
- Payments, booking, scheduling and recordings are not implemented.
- No production user dashboard or administration interface exists.
- Voice, video and persona presentation are not implemented.
- T1, T2 and T3 commercial workflows are not yet implemented.

The engineering team should use the existing prototype as a starting point and assess its suitability before extending or restructuring it.

## 4. Core Agent Architecture

The four permanent agents have the following responsibilities.

| Agent | Primary responsibility |
|---|---|
| Strategy | Business strategy, opportunities and strategic options |
| Research | Research, facts, evidence and market context |
| Critic | Challenge assumptions, identify contradictions, risks and gaps |
| Synthesizer | Consolidate deliberation into coherent outcomes |

Additional specialist agents should be configurable according to the industry and topic.

Examples include:

- Real Estate Specialist
- Finance Specialist
- Marketing Specialist
- Legal and Compliance Specialist
- Operations Specialist
- Technology Specialist
- Healthcare Business Specialist

The architecture should allow new specialist agents to be added without rewriting the core orchestration engine.

## 5. Expected Deliberation Workflow

The intended AI execution workflow is:

1. Receive the approved roundtable topic and business context.
2. Select the relevant core and specialist agents.
3. Allow agents to conduct their initial analysis.
4. Share relevant findings between agents.
5. Conduct multiple rounds of review, challenge and refinement.
6. Identify contradictions, unsupported claims and missing evidence.
7. Validate evidence status and preserve source provenance.
8. Produce a final synthesized output.
9. Store the execution record and associated evidence.
10. Make the output available through the relevant tier's presentation workflow.

The number of deliberation rounds and agent composition should be configurable.

## 6. Product Development Scope

### T1 — Discover

Public, ticketed AI roundtables.

Expected functionality:

- Administrator-created topics and schedules.
- Public roundtable listings.
- Registered-user access.
- Individual roundtable ticket purchases.
- Multi-agent discussion presentation.
- Viewing-only audience experience.
- On-demand recordings available for four months.
- Distinct named AI personas and voices.

### T2 — Showcase

Sponsored public roundtables featuring a member's business or project.

Expected functionality:

- Member commissioning workflow.
- AI facilitator interview.
- Sector-based topic and research preparation.
- Integration of the member's business or project as a case study.
- Explicit business/project identification during the public roundtable.
- Administrative marketing and promotion workflow.
- On-demand recordings available for four months.

Some T2 operational details remain subject to product decisions documented in the requirements.

### T3 — Decide

Private, commissioned AI roundtables.

Expected functionality:

- Client topic submission.
- Structured AI facilitator interview.
- Business Brief generation.
- Client review, correction and approval.
- Payment and scheduling workflow.
- Private multi-agent deliberation.
- Live viewing and on-demand recording.
- Secure dashboard and viewing-link access.
- Four-month recording availability.
- Strict client-level privacy.

The typical session duration is approximately 15–20 minutes.

### T3 Optional Paid Add-ons

**Interactive Roundtable**

Allows the client to participate during agent deliberation through the AI facilitator.

**Comprehensive Business Strategy Package**

A separately priced deliverable containing:

- Full business diagnosis.
- Market research.
- Strategic options.
- Financial implications.
- Risks.
- KPIs.
- 30/60/90-day action plan.
- Implementation roadmap.
- Priorities, responsibilities and measurable milestones.

These add-ons are optional and are not part of the standard T3 package.

## 7. Expected Engineering Deliverables

The development engagement should cover the following areas.

### A. Backend and AI Engine

- Production-ready agent architecture.
- Multi-round deliberation orchestration.
- Specialist-agent registration and configuration.
- Provider-neutral LLM integration.
- Live research integration.
- Evidence provenance and validation.
- Structured output generation.
- Error handling, retries and execution logging.

### B. Frontend

- Responsive user interface.
- User registration and authentication.
- User dashboards.
- T1, T2 and T3 service interfaces.
- Roundtable viewing experience.
- Recording access.
- Administration interface.

### C. Business Workflows

- T1 listing and ticketing.
- T2 commissioning and promotion.
- T3 onboarding and Business Brief approval.
- Payment processing.
- Scheduling and rescheduling.
- Private session management.
- Optional add-on purchase and delivery.

### D. Media and Presentation

- Named AI personas.
- Distinct agent voices.
- Audio presentation.
- Roundtable recording.
- Secure playback.
- Live-session presentation.

### E. Production Infrastructure

- Database and persistence.
- Secure authentication and authorization.
- Payment integration.
- Cloud deployment.
- Logging and monitoring.
- Backup and recovery.
- Security and privacy controls.

## 8. Engineering Expectations

The implementation should follow these principles:

1. **Modular architecture:** Keep agents, orchestration, APIs, business workflows and presentation layers independently maintainable.
2. **Provider neutrality:** Avoid hard dependency on one LLM provider.
3. **Extensibility:** New agents, industries and service tiers should be configurable.
4. **Evidence integrity:** Preserve source references and distinguish verified information from AI-generated hypotheses.
5. **Privacy:** Enforce strict separation between private T3 sessions and public T1/T2 content.
6. **Scalability:** Support asynchronous AI execution and concurrent sessions.
7. **Testability:** Provide automated tests for critical workflows.
8. **Maintainability:** Deliver clear code, documentation and deployment instructions.

## 9. Existing Project Documentation

The repository includes the following specifications:

| Document | Purpose |
|---|---|
| `README.md` | Project introduction and setup |
| `ROADMAP.md` | Development roadmap |
| `ARCHITECTURE.md` | Proposed system architecture |
| `AGENT_PROTOCOL.md` | Agent roles and communication protocol |
| `PRODUCT_REQUIREMENTS.md` | T1, T2 and T3 product requirements |
| `ACCEPTANCE_CRITERIA.md` | Measurable acceptance conditions |

These documents should be reviewed together before implementation.

Where a requirement is marked TBD or remains undecided, the engineering team should seek product-owner approval rather than assume a commercial or operational policy.

## 10. Suggested Development Phases

| Phase | Scope |
|---|---|
| 1 | Review existing prototype and finalize technical architecture |
| 2 | Complete multi-agent orchestration and research capabilities |
| 3 | Build platform foundation, authentication and persistence |
| 4 | Implement T1 workflows |
| 5 | Implement T2 workflows |
| 6 | Implement T3 workflows |
| 7 | Implement audio, recording and presentation capabilities |
| 8 | Integrate optional paid add-ons |
| 9 | Testing, security, deployment and production handover |

The final sequencing should be agreed with the engineering team.

## 11. Definition of Successful Handover

The engagement is considered successfully delivered when:

- The agreed T1, T2 and T3 requirements are implemented.
- The core multi-agent engine supports configurable multi-round deliberation.
- Evidence and source attribution requirements are met.
- All critical user journeys pass acceptance testing.
- Private-session access controls are verified.
- The platform is deployed in the agreed production environment.
- Automated tests and test reports are delivered.
- Complete source code and deployment documentation are handed over.
- Outstanding issues and deferred requirements are documented.

The detailed pass/fail conditions are defined in `ACCEPTANCE_CRITERIA.md`.

## 12. Scope and Commercial Decisions

The following items require product-owner confirmation before final implementation:

- T1 ticket pricing.
- T2 sponsored package pricing and publication workflow.
- T3 base and add-on pricing.
- Payment gateway and invoicing.
- Scheduling and rescheduling policies.
- T2 agent composition and presentation format.
- Recording storage and retention implementation.
- Numerical performance and availability targets.
- Final cloud infrastructure and deployment configuration.

These decisions should be documented and incorporated into the development plan.

## 13. Project Ownership and Communication

**Product:** AciteCreatives AI Roundtable  
**Owner:** AciteCreatives  
**Repository:** https://github.com/amitabhisgood/acitecreatives-ai-roundtable

The product owner will provide product direction, clarify requirements and approve material changes in scope.

The engineering team is expected to provide:

- Technical implementation proposals.
- Development milestones.
- Progress demonstrations.
- Test evidence.
- Documentation.
- Final source-code and deployment handover.

Major requirements, scope changes and delivery decisions should be documented in writing.

---

**End of Handoff Document**