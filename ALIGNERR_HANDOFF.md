# Alignerr Engineering Handoff
## AciteCreatives AI Roundtable Platform

**Project:** AciteCreatives AI Roundtable  
**Repository:** https://github.com/amitabhisgood/acitecreatives-ai-roundtable  
**Product owner:** AciteCreatives  
**Existing production platform:** https://www.acitecreatives.com/  
**Document purpose:** Engineering handoff and development scope

---

## 1. Project Overview

AciteCreatives AI Roundtable is a multi-agent AI platform designed to simulate structured business discussions involving specialised AI agents.

Instead of relying on a single chatbot, the platform brings together multiple AI personas with distinct responsibilities. These agents research, analyse, challenge assumptions, evaluate risks and synthesise recommendations through structured deliberation.

The platform is designed around three commercial service tiers:

| Tier | Name | Purpose |
|---|---|---|
| T1 | Discover | Paid access to public AI roundtables |
| T2 | Showcase | Sponsored public roundtables featuring a member's business or project |
| T3 | Decide | Private, commissioned AI roundtables for individual clients |

The target market is Indian MSMEs, entrepreneurs and business professionals, with scope for broader markets.

### Existing AciteCreatives Platform

AciteCreatives.com is the existing production application.

Its frontend uses Angular 19, with an existing Google Cloud Run backend integration pattern and Firebase infrastructure.

The current frontend-to-backend communication uses structured JSON requests and responses through Cloud Run services.

The Roundtable service will be integrated into this existing application rather than developed as an unrelated standalone product.

The planned integration includes a Roundtable menu entry, Angular-based user interfaces and additional Cloud Run services supporting Python-based AI functionality.

## 2. Product Vision

Build an AI-powered virtual business advisory environment where multiple autonomous, specialised agents can deliberate on business topics and produce structured, evidence-aware outcomes.

The intended experience should feel like observing a discussion among specialists rather than receiving a generic chatbot response.

The platform should support:

- Multiple AI agents with distinct personas and responsibilities.
- Autonomous and dynamic agent behaviour.
- Structured multi-round deliberation.
- Industry-specific specialist agents.
- Contextual memory and knowledge retention.
- Dynamic agent-to-agent communication.
- Research using relevant external sources.
- Evidence attribution and hypothesis identification.
- Synthesised conclusions and recommendations.
- Audio-enabled agent personas.
- Public and private roundtable experiences.
- Commercial service tiers and paid add-ons.

## 3. Existing Platform and Integration Architecture

### 3.1 Existing Production Environment

The existing AciteCreatives application provides the production integration baseline.

| Component | Existing technology |
|---|---|
| Production website | AciteCreatives.com |
| Frontend | Angular 19 |
| Frontend architecture | Angular standalone architecture |
| Backend service integration | Google Cloud Run |
| Frontend/backend communication | REST-style service calls using JSON |
| Supporting infrastructure | Firebase and Google Cloud |

The existing application already follows a frontend-to-Cloud-Run service communication pattern.

### 3.2 Roundtable Integration Strategy

Roundtable will be introduced as an additional service within the existing AciteCreatives application.

The planned integration includes:

- A Roundtable menu entry in the existing Angular application.
- Roundtable-specific Angular interfaces.
- Integration with existing authentication and application services where appropriate.
- Additional Cloud Run backend services.
- Python-based FastAPI APIs and AI orchestration.
- Structured JSON communication between Angular and backend services.
- Firebase and Google Cloud infrastructure reuse where appropriate.

The existing application and its current services must remain operational throughout development.

### 3.3 Progressive Backend Extension

The current application uses JSON-based Cloud Run service calls.

Roundtable will extend this pattern by introducing Python-based backend processing.

The intended flow is:

1. Angular initiates a Roundtable request.
2. Angular sends structured JSON to the appropriate Cloud Run service.
3. Cloud Run invokes the relevant Python/FastAPI application logic.
4. The Python application coordinates agents and LLM operations.
5. The backend returns structured JSON.
6. Angular displays the resulting information.

Most Python-based agent and orchestration functionality will be accessed through Cloud Run services.

Existing services should not be unnecessarily rewritten or replaced.

### 3.4 Frontend Implementation Scope

The existing Angular 19 production application is the frontend integration baseline.

The Roundtable frontend should be implemented within the existing application architecture, subject to repository and deployment review.

Required frontend baseline:

- Angular 19.
- Angular standalone architecture.
- Tailwind CSS v4.

The engineering team must assess the existing frontend repository and recommend the appropriate integration structure before implementation.

A separate Angular application should not be created without product-owner approval.

## 4. Current Roundtable Prototype Status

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

The AI Facilitator is not yet implemented. Dynamic topic analysis, LLM-driven specialist selection and specialist-agent instantiation through `BaseAgent` are planned engineering deliverables, not current prototype capabilities.

In particular:

- The current orchestrator performs an initial agent sequence, not the complete planned multi-round deliberation workflow.
- The AI Facilitator, including its user-interview and topic-analysis capabilities, is not implemented.
- LLM-driven specialist identification and dynamic specialist-agent creation through `BaseAgent` are not implemented.
- Agents do not yet have full autonomous decision-making capabilities.
- Persistent agent-specific and shared contextual memory are not implemented.
- Dynamic inter-agent communication beyond the current orchestrated execution flow is not implemented.
- Live external research and source verification are not fully implemented.
- Evidence validation is currently basic.
- Production Firebase integration is not implemented in the Roundtable prototype.
- Authentication and authorization are not implemented in the Roundtable prototype.
- No production database persistence is implemented.
- Payments, booking, scheduling and recordings are not implemented.
- No Roundtable-specific user dashboard or administration interface exists.
- Voice, video and persona presentation are not implemented.
- Roundtable frontend integration into the existing Angular application is not implemented.
- T1, T2 and T3 commercial workflows are not yet implemented.

The engineering team should review the existing prototype and assess its suitability before extending or restructuring it.

Existing functionality should be preserved where appropriate. Any proposed architectural replacement should be discussed with the product owner.

## 5. Core Agent Architecture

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

### 5.1 BaseAgent and Dynamic Specialist Creation

The intended architecture should provide a common `BaseAgent` class defining the shared interface and capabilities required by participating agents.

Specialist agents should extend `BaseAgent`, inheriting common capabilities such as role configuration, LLM access, context handling, memory access and structured message exchange. Each specialist subclass should define its own domain role, instructions and analytical behaviour.

The planned specialist-selection workflow is:

1. The AI Facilitator analyses the submitted topic and business context using an LLM.
2. It identifies the specialist expertise required and recommends suitable specialist-agent types.
3. The Agent Orchestrator validates the proposed agent composition and instantiates the selected specialist subclasses through `BaseAgent`.
4. The Orchestrator registers and coordinates the selected agents for the Roundtable.

The system should support configurable specialist-agent definitions rather than relying on a fixed list of hardcoded participants.

This dynamic selection and creation workflow is a planned capability and is not implemented in the current prototype.

## 6. Autonomous Agent Requirements

Autonomous, dynamic agents are a fundamental product requirement.

Each agent is intended to be a software unit with a specialised role, an LLM connection and access to relevant contextual memory.

The agent's contributions must be generated dynamically at runtime rather than relying on hardcoded discussion statements or responses.

### 6.1 Agent Capabilities

Each agent should support:

1. **Role-based execution:** Understand and operate within its assigned specialist responsibility.
2. **Independent analysis:** Analyse available information and generate its own findings.
3. **Dynamic decision-making:** Determine what further analysis, information or clarification is needed.
4. **Contextual memory:** Access relevant previous findings, discussion history and business context.
5. **Inter-agent communication:** Exchange structured messages, questions, evidence and challenges with other agents.
6. **Adaptive behaviour:** Modify subsequent contributions in response to new information and challenges.
7. **Goal-oriented execution:** Work towards the assigned roundtable objective.
8. **Evidence awareness:** Preserve source attribution and uncertainty when communicating findings.

### 6.2 Agent Memory

The memory architecture should provide:

- Agent-specific working memory.
- Shared roundtable context.
- Session history.
- Relevant previous findings.
- Retrieval of approved business knowledge.
- Controlled persistence and retention.
- Privacy-aware separation of client information.

Memory should support continuity across deliberation rounds and, where appropriate, subsequent sessions.

### 6.3 Agent Communication

Agents must be able to communicate through structured messages coordinated by the Roundtable Orchestrator.

Communication should support:

- Sharing findings.
- Asking questions.
- Challenging conclusions.
- Requesting further analysis.
- Providing supporting evidence.
- Identifying disagreements.
- Updating previous conclusions.

The communication mechanism should not be limited to a fixed sequence of predetermined agent calls.

### 6.4 Autonomous Decision-Making

Agents should be able to determine their next appropriate analytical action based on:

- The assigned topic.
- Their specialist role.
- Available contextual information.
- Findings from other agents.
- Identified evidence gaps.
- Unresolved disagreements.
- Roundtable objectives.

The orchestrator supervises execution, resource allocation, communication and termination conditions.

The system should support configurable limits to prevent uncontrolled agent execution.

## 7. AI Facilitator and Roundtable Orchestrator

The production architecture must distinguish the AI Facilitator from the Roundtable Orchestrator. They are separate components with complementary responsibilities.

### 7.1 AI Facilitator

The AI Facilitator is the user-facing conversational component, particularly for T2 and T3 onboarding.

Its planned responsibilities include:

- Interacting with the registered user who initiates a T2 or T3 topic.
- Using an LLM to understand the user's objectives and clarify the submitted topic.
- Conducting a structured interview to collect relevant business context.
- Identifying missing information and asking follow-up questions.
- Preparing a structured Business Brief for user review and approval where required.
- Analysing the topic to identify the specialist expertise required.
- Recommending suitable specialist-agent types to the Orchestrator.
- Facilitating permitted user-to-agent interaction during T2/T3 workflows.

The AI Facilitator is not one of the four permanent deliberating agents. It supports onboarding, topic understanding, specialist selection and permitted user interaction.

The AI Facilitator is not implemented in the current prototype and is part of the planned engineering scope.

### 7.2 Roundtable Orchestrator — Agent Manager

The Roundtable Orchestrator is the central coordination component and acts as the Agent Manager.

Its responsibilities include:

- Receiving topic and Business Brief information prepared through the AI Facilitator.
- Managing core and specialist-agent registration and selection.
- Instantiating approved specialist-agent subclasses through the common `BaseAgent` interface.
- Coordinating agent execution.
- Facilitating agent-to-agent communication.
- Maintaining shared discussion context.
- Managing memory access.
- Tracking deliberation progress.
- Identifying unresolved issues.
- Managing additional analysis requests.
- Monitoring execution limits.
- Coordinating final synthesis.
- Maintaining execution records.

### User Participation

The AI Facilitator manages the conversational interview and clarification process. The Orchestrator coordinates the resulting user interaction with the Roundtable workflow where the service tier permits it.

**T1 — Discover:**

- Registered ticket holders can watch the public roundtable.
- Audience participation is not included.

**T2 — Showcase:**

- The topic initiator provides business and project context during onboarding.
- The orchestrator coordinates the facilitator-led interview and captures the relevant information.
- Public discussion focuses on the broader sector topic and incorporates the member's business as a case study.

**T3 — Decide:**

- The orchestrator coordinates the client onboarding process.
- The AI facilitator collects and validates business context.
- Client participation during deliberation is available as an optional paid add-on.
- The orchestrator manages that interaction when purchased.

The orchestrator should track participation and interaction depth where relevant to T2 and T3 workflows.

## 8. Expected Deliberation Workflow

The intended AI execution workflow is:

1. Receive the approved roundtable topic and business context.
2. Select the relevant core and specialist agents.
3. Load the appropriate shared and agent-specific context.
4. Allow agents to conduct their initial analysis.
5. Share relevant findings between agents.
6. Allow agents to evaluate findings and determine further analytical actions.
7. Conduct multiple rounds of review, challenge and refinement.
8. Identify contradictions, unsupported claims and missing evidence.
9. Request additional analysis where necessary.
10. Validate evidence status and preserve source provenance.
11. Continue deliberation until configured completion conditions are met.
12. Produce a final synthesised output.
13. Store the execution record, contextual memory and associated evidence.
14. Make the output available through the relevant tier's presentation workflow.

The number of deliberation rounds, agent composition and termination conditions should be configurable.

## 9. Product Development Scope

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

## 10. Expected Engineering Deliverables

The development engagement should cover the following areas.

### A. Frontend — Existing Angular 19 Application

**Required technology: Angular 19 with standalone architecture and Tailwind CSS v4.**

The Roundtable frontend must be integrated into the existing AciteCreatives Angular application.

Expected deliverables:

- Review of the existing Angular application and its routing structure.
- Roundtable menu integration.
- Angular 19 standalone application architecture.
- Standalone components, directives and pipes.
- Roundtable application routing and navigation.
- Integration with existing authentication where appropriate.
- User dashboards.
- T1, T2 and T3 service interfaces.
- Roundtable commissioning and onboarding.
- Business Brief review and approval interface.
- Payment and booking interfaces.
- Roundtable viewing experience.
- Recording access.
- Administration interface.
- Agent discussion presentation interface.
- Responsive layouts for desktop, tablet and mobile.
- Reusable UI components and consistent styling.

The existing Angular application's structure and functionality must be preserved.

The frontend should communicate with backend services using documented REST APIs and JSON.

A separate Angular application or independent deployment must not be introduced without product-owner approval.

### B. Backend and AI Engine

- Production-ready agent architecture.
- AI Facilitator implementation using an LLM.
- Topic understanding, clarification and structured user interviews for T2/T3.
- Business Brief generation, review and approval workflow support.
- LLM-driven identification and recommendation of specialist expertise.
- Common `BaseAgent` interface and specialist-agent subclass architecture.
- Dynamic specialist-agent instantiation, configuration and registration through the Orchestrator.
- Python/FastAPI services.
- Cloud Run deployment.
- Autonomous agent execution.
- Multi-round deliberation orchestration.
- Specialist-agent registration and configuration.
- Dynamic agent-to-agent communication.
- Agent-specific and shared contextual memory.
- Provider-neutral LLM integration.
- Live research integration.
- Evidence provenance and validation.
- Structured JSON output generation.
- Error handling, retries and execution logging.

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

- Firebase and Google Cloud integration.
- Database and persistence.
- Secure authentication and authorization.
- Payment integration.
- Cloud Run deployment.
- Logging and monitoring.
- Backup and recovery.
- Security and privacy controls.

## 11. Technology Stack

The following is the specified technology baseline and proposed production stack.

| Component | Technology |
|---|---|
| Existing production frontend | Angular 19 |
| Roundtable frontend | Existing Angular 19 application |
| Frontend architecture | Standalone components and standalone application architecture |
| Frontend styling | Tailwind CSS v4 |
| Frontend language | TypeScript |
| Frontend/backend communication | REST APIs, JSON |
| Existing cloud backend pattern | Google Cloud Run |
| Roundtable backend | Python, FastAPI |
| Data validation | Pydantic |
| AI orchestration | Custom Python multi-agent framework |
| LLM integration | Provider-neutral adapter |
| Initial LLM providers | Mock, Google Gemini |
| Agent memory | Firestore-backed contextual memory |
| Authentication | Firebase Authentication |
| Persistence | Cloud Firestore |
| Testing | Pytest and Angular testing tools |
| API documentation | FastAPI Swagger/OpenAPI |
| Backend deployment | Google Cloud Run |
| Existing frontend hosting | Firebase Hosting |
| Recording storage | Google Cloud Storage |

### Technology and Version Requirements

- Angular must use version 19 as the agreed frontend baseline.
- The existing Angular application is the integration target.
- Angular development should follow the standalone architecture.
- Tailwind CSS must use the v4 configuration and integration approach.
- Compatible TypeScript, Node.js and Angular CLI versions must be selected according to Angular 19 requirements.
- Exact dependency versions should be recorded in project manifests and lockfiles.
- Existing application dependencies and build configuration must be reviewed before modification.
- Any proposed major framework upgrade, separate frontend deployment or technology substitution requires product-owner approval.

The existing backend prototype uses Python, FastAPI and Pydantic. The Roundtable-specific frontend and remaining production integrations are planned development deliverables.

## 12. API and Integration Requirements

The frontend and backend should communicate through documented, versioned REST APIs.

Expected requirements:

- Follow the existing AciteCreatives Angular-to-Cloud-Run integration pattern.
- Define API contracts before integrating major frontend workflows.
- Use JSON request and response structures.
- Provide consistent response and error formats.
- Implement authentication and authorization for protected endpoints.
- Document endpoints using OpenAPI/Swagger.
- Validate request and response data.
- Handle asynchronous roundtable execution and status updates.
- Support appropriate timeout, retry and failure handling.
- Keep LLM provider credentials and other secrets on the backend.
- Avoid exposing private business information through public APIs.
- Preserve existing application services and API behaviour.
- Introduce Roundtable backend services without unnecessarily disrupting existing production functionality.

The engineering team should provide API documentation and integration examples as part of the handover.

## 13. Engineering Expectations

The implementation should follow these principles:

1. **Modular architecture:** Keep agents, orchestration, APIs, business workflows and presentation layers independently maintainable.
2. **Provider neutrality:** Avoid hard dependency on one LLM provider.
3. **Autonomy:** Implement dynamic agent behaviour rather than hardcoded discussion sequences.
4. **Memory:** Provide contextual memory and appropriate persistence for agents.
5. **Communication:** Support structured dynamic communication between agents.
6. **Extensibility:** New agents, industries and service tiers should be configurable.
7. **Evidence integrity:** Preserve source references and distinguish verified information from AI-generated hypotheses.
8. **Privacy:** Enforce strict separation between private T3 sessions and public T1/T2 content.
9. **Scalability:** Support asynchronous AI execution and concurrent sessions.
10. **Testability:** Provide automated tests for critical workflows.
11. **Maintainability:** Deliver clear code, documentation and deployment instructions.
12. **Frontend consistency:** Use Angular 19 standalone architecture and Tailwind CSS v4 consistently.
13. **Configuration management:** Keep environment-specific settings and secrets outside committed source code.
14. **Production continuity:** Preserve existing AciteCreatives services and application functionality.
15. **Integration compatibility:** Follow the established Cloud Run and JSON communication pattern.

## 14. Existing Project Documentation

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

## 15. Suggested Development Phases

| Phase | Scope |
|---|---|
| 1 | Review existing AciteCreatives Angular application, Cloud Run services and Python prototype |
| 2 | Finalize integration architecture and API contracts |
| 3 | Implement the AI Facilitator, BaseAgent specialist architecture and dynamic specialist selection |
| 4 | Implement autonomous agents, contextual memory and dynamic communication |
| 5 | Complete multi-round orchestration and research capabilities |
| 6 | Integrate Roundtable interfaces into the existing Angular 19 application using Tailwind CSS v4 |
| 7 | Implement authentication, persistence and API integration |
| 8 | Implement T1 workflows |
| 9 | Implement T2 workflows |
| 10 | Implement T3 workflows |
| 11 | Implement audio, recording and presentation capabilities |
| 12 | Integrate optional paid add-ons |
| 13 | Testing, security, deployment and production handover |

The final sequencing should be agreed with the engineering team.

## 16. Definition of Successful Handover

The engagement is considered successfully delivered when:

- The agreed T1, T2 and T3 requirements are implemented.
- Roundtable is integrated into the existing AciteCreatives Angular 19 application.
- The Roundtable menu and navigation work correctly.
- Tailwind CSS v4 is correctly integrated and used for frontend styling.
- Existing production functionality remains operational.
- Cloud Run backend services are integrated with the Angular frontend.
- Python-based agent and orchestration services execute through the agreed backend architecture.
- The AI Facilitator supports the agreed T2/T3 interview, topic-understanding and Business Brief workflows.
- Specialist expertise can be identified from the topic using the agreed LLM-driven process.
- Specialist agents can be instantiated through `BaseAgent` subclasses and registered by the Orchestrator.
- The core multi-agent engine supports configurable autonomous multi-round deliberation.
- Agents support contextual memory and dynamic communication.
- Evidence and source attribution requirements are met.
- Frontend and backend API integration is documented.
- All critical user journeys pass acceptance testing.
- Responsive frontend behaviour is verified.
- Private-session access controls are verified.
- The platform is deployed in the agreed production environment.
- Automated tests and test reports are delivered.
- Complete source code and deployment documentation are handed over.
- Environment configuration and deployment instructions are documented.
- Outstanding issues and deferred requirements are documented.

The detailed pass/fail conditions are defined in `ACCEPTANCE_CRITERIA.md`.

## 17. Scope and Commercial Decisions

The following items require product-owner confirmation before final implementation:

- T1 ticket pricing.
- T2 sponsored package pricing and publication workflow.
- T3 base and add-on pricing.
- Payment gateway and invoicing.
- Scheduling and rescheduling policies.
- T2 agent composition and presentation format.
- Recording storage and retention implementation.
- Numerical performance and availability targets.
- Final Cloud Run service boundaries and deployment configuration.
- Exact Firebase service integration and data ownership.
- Integration boundaries with existing AciteCreatives services.

These decisions should be documented and incorporated into the development plan.

## 18. Project Ownership and Communication

**Product:** AciteCreatives AI Roundtable  
**Owner:** AciteCreatives  
**Existing production application:** https://www.acitecreatives.com/  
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