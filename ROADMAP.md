# AciteCreatives AI Roundtable — Development Roadmap

## 1. Project Objective

Develop a multi-agent AI collaboration platform for Indian MSMEs, offering three distinct services:

- **T1 — Discover:** Public, ticketed sector and business discussions.
- **T2 — Showcase:** Sponsored public sector roundtables featuring a member's business as a case study.
- **T3 — Decide:** Private, commissioned business roundtables with optional premium services.

The platform will use a shared AI orchestration engine with tier-specific workflows, access controls and commercial features.

## 2. Current Development Status

### Completed — Project Foundation

- [x] Defined product vision and three-tier service model.
- [x] Established initial system architecture.
- [x] Defined agent communication protocol.
- [x] Created Python backend project structure.
- [x] Implemented FastAPI application.
- [x] Defined structured agent input and output models.
- [x] Implemented provider-neutral LLM interface.
- [x] Implemented Mock and Gemini providers.

### Completed — Initial Multi-Agent Prototype

- [x] Implemented Strategy Agent.
- [x] Implemented Research Agent.
- [x] Implemented Critic Agent.
- [x] Implemented Synthesizer Agent.
- [x] Implemented Roundtable Orchestrator.
- [x] Implemented sequential agent execution.
- [x] Implemented structured agent outputs.
- [x] Implemented evidence classification.
- [x] Implemented basic evidence provenance validation.
- [x] Integrated the orchestration workflow with FastAPI.
- [x] Added API and orchestration tests.
- [x] Verified the prototype using automated tests.
- [x] Published the source code to GitHub.

**Current prototype limitation:** The orchestrator currently executes Strategy and Research agents, followed by one Critic review and one Synthesis stage. Full multi-round deliberation, live external research and production-grade evidence verification remain to be implemented.

## 3. Remaining Development Roadmap

### Phase 1 — Strengthen the AI Engine

- [ ] Implement configurable specialist-agent selection.
- [ ] Introduce industry-specific specialist agents.
- [ ] Implement multi-round agent deliberation.
- [ ] Allow agents to challenge and revise earlier findings.
- [ ] Implement contradiction and disagreement tracking.
- [ ] Improve evidence provenance and source verification.
- [ ] Integrate live internet research.
- [ ] Implement execution tracing and audit logs.
- [ ] Introduce agent failure recovery and retry policies.
- [ ] Evaluate output quality and consistency.

### Phase 2 — Product Requirements and Backend Design

- [ ] Finalise detailed T1, T2 and T3 requirements.
- [ ] Define tier-specific workflows.
- [ ] Define complete API specifications.
- [ ] Define user, business, roundtable and session data models.
- [ ] Define authentication and role-based access controls.
- [ ] Design persistence and recording metadata.
- [ ] Define payment and subscription integration.
- [ ] Define scheduling and booking workflows.
- [ ] Define privacy and data-retention policies.

### Phase 3 — T1: Discover

- [ ] Develop administrator topic and schedule management.
- [ ] Implement user registration.
- [ ] Implement ticket purchase and access validation.
- [ ] Implement public roundtable scheduling.
- [ ] Integrate core and industry-specific agents.
- [ ] Implement live viewing.
- [ ] Implement recording and four-month access.
- [ ] Implement public roundtable discovery and archives.

### Phase 4 — T2: Showcase

- [ ] Implement sponsored roundtable commissioning.
- [ ] Develop AI facilitator onboarding interviews.
- [ ] Capture and structure member business information.
- [ ] Implement sector-based research and discussion.
- [ ] Incorporate the member's business as a named case study.
- [ ] Implement sponsored package payments.
- [ ] Integrate administrator marketing workflows.
- [ ] Implement public distribution and viewing.
- [ ] Implement recording and four-month access.

### Phase 5 — T3: Decide

- [ ] Implement private roundtable commissioning.
- [ ] Develop structured AI facilitator interviews.
- [ ] Generate Business Briefs.
- [ ] Implement client review and approval of Business Briefs.
- [ ] Implement payment-before-generation workflow.
- [ ] Implement automatic live-session slot generation.
- [ ] Implement client slot selection.
- [ ] Implement private roundtable execution.
- [ ] Implement secure live viewing.
- [ ] Implement on-demand recordings with four-month access.
- [ ] Implement rescheduling and cancellation rules.
- [ ] Implement private dashboard and session history.

### Phase 6 — T3 Premium Add-ons

**Interactive Roundtable**

- [ ] Allow clients to participate during agent deliberations.
- [ ] Route client contributions through the AI facilitator.
- [ ] Ensure agent responses incorporate relevant client input.

**Comprehensive Business Strategy Package**

- [ ] Full business diagnosis.
- [ ] Market and competitive research.
- [ ] Strategic options and recommendations.
- [ ] Financial implications.
- [ ] Risks and mitigation measures.
- [ ] Key performance indicators.
- [ ] 30/60/90-day action plan.
- [ ] Implementation roadmap with priorities, responsibilities and measurable milestones.

Both add-ons will be optional and separately priced.

### Phase 7 — User Interface and Administration

- [ ] Develop responsive frontend.
- [ ] Implement user registration and authentication.
- [ ] Develop customer dashboards.
- [ ] Develop roundtable discovery and commissioning interfaces.
- [ ] Implement payment and invoice interfaces.
- [ ] Develop secure roundtable viewing interfaces.
- [ ] Develop administrator dashboard.
- [ ] Implement user, content and booking management.
- [ ] Implement reporting and operational monitoring.

### Phase 8 — Quality Assurance and Deployment

- [ ] Expand automated unit and integration tests.
- [ ] Implement end-to-end workflow tests.
- [ ] Test access controls and privacy separation.
- [ ] Test payment, scheduling and recording workflows.
- [ ] Evaluate AI output quality.
- [ ] Perform performance and security testing.
- [ ] Configure production infrastructure.
- [ ] Deploy backend services.
- [ ] Deploy frontend.
- [ ] Establish monitoring, logging and backup procedures.

## 4. Cross-Platform Design Requirements

The platform must support:

- Four permanent core agents: Strategy, Research, Critic and Synthesizer.
- Dynamic selection of industry-specific specialist agents.
- Provider-neutral LLM integration.
- Multiple rounds of structured deliberation.
- Evidence attribution and explicit hypothesis classification.
- Traceable agent contributions.
- Secure separation of public and private sessions.
- Configurable tier-specific workflows.
- English at launch, with Indian-language support planned.
- Extensible APIs and modular architecture.

## 5. Development and Delivery Strategy

The existing repository is the initial working prototype and technical foundation.

The remaining platform development is intended to be undertaken through a structured software engineering engagement.

Expected development deliverables:

1. Reviewed and finalised product requirements.
2. Detailed technical architecture.
3. Backend implementation and APIs.
4. Frontend and user experience.
