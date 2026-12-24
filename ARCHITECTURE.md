# AciteCreatives AI Roundtable — System Architecture

## 1. Purpose

AciteCreatives AI Roundtable is a multi-agent AI business intelligence and decision-support platform designed primarily for Indian Micro, Small and Medium Enterprises (MSMEs).

The platform coordinates specialised AI agents to research, analyse, debate and synthesise business topics into structured discussions and actionable recommendations.

It offers three service tiers:

- **T1 — Discover:** Public, ticketed sector roundtables.
- **T2 — Showcase:** Sponsored public sector roundtables featuring a member's business as a case study.
- **T3 — Decide:** Private, commissioned business roundtables.

All three tiers share a common AI orchestration engine but have different commissioning, access, scheduling, privacy and commercial workflows.

The Roundtable service is planned as an integrated extension of the existing AciteCreatives production platform at https://www.acitecreatives.com/.

---

## 2. Architectural Principles

The architecture follows these principles:

1. Integration with the existing AciteCreatives platform.
2. Modular and extensible components.
3. Separation of AI orchestration from business workflows.
4. Provider-neutral LLM integration.
5. Structured communication between agents.
6. Evidence attribution and provenance tracking.
7. Configurable specialist-agent selection.
8. Autonomous, dynamic agent behaviour.
9. Contextual memory and knowledge retention.
10. Multi-round deliberation.
11. Secure separation of public and private content.
12. Independently testable APIs and services.
13. Scalable cloud deployment.
14. Reuse of existing infrastructure wherever practical.

---

## 3. Existing AciteCreatives Platform and Integration Strategy

### 3.1 Existing Production Platform

AciteCreatives.com is the existing production application.

Its frontend uses:

- Angular 19.
- Angular standalone architecture.

The existing application communicates with backend services through Google Cloud Run.

The current service integration pattern uses structured JSON requests and responses.

Firebase and Google Cloud provide the existing application infrastructure and supporting services.

### 3.2 Existing Backend Integration Pattern

The existing architecture follows this general flow:

1. Angular initiates an application request.
2. The frontend sends a structured JSON request to the relevant Cloud Run service.
3. The Cloud Run service processes the request.
4. The service returns a JSON response.
5. Angular processes and displays the result.

This existing integration pattern provides the foundation for Roundtable backend services.

### 3.3 Roundtable Integration

The Roundtable service will be integrated into the existing AciteCreatives application.

The planned integration includes:

- A Roundtable menu entry in the existing Angular application.
- Angular-based Roundtable interfaces.
- Integration with existing authentication and application services where appropriate.
- JSON-based communication with backend APIs.
- Cloud Run services for Roundtable business logic and AI execution.
- Python-based AI orchestration and agent services.

Roundtable will therefore be an integrated service within the AciteCreatives ecosystem rather than an unrelated standalone platform.

### 3.4 Progressive Backend Evolution

The existing Cloud Run integration pattern currently uses JSON-based processing.

The Roundtable implementation will extend this pattern by introducing Python-based services.

Most Python-based agent and orchestration functionality will be invoked through Cloud Run services.

The intended request flow is:

Angular frontend → Cloud Run API/service → Python application logic → AI orchestration and agents → structured JSON response → Angular frontend.

Existing application services should continue operating independently.

The introduction of Python must not unnecessarily disrupt existing production functionality.

---

## 4. High-Level Architecture

The proposed system consists of the following logical layers.

### 4.1 Presentation Layer — Angular Frontend

**Technology: Angular 19 standalone architecture and Tailwind CSS v4.**

The Roundtable frontend will be integrated into the existing AciteCreatives Angular application.

It will provide interfaces for:

- Public visitors.
- Registered members.
- T2 sponsoring members.
- T3 private clients.
- Platform administrators.

The Angular application will provide:

- User registration and authentication interfaces.
- Roundtable discovery and commissioning.
- Business onboarding and Business Brief approval.
- Payment and booking interfaces.
- Live roundtable viewing.
- Recording access.
- User dashboards and session history.
- Administrative management.
- Roundtable interaction interfaces where permitted.

The frontend will communicate with backend services through REST APIs using JSON.

Authentication tokens and user permissions will be handled through the defined security architecture.

**Implementation status:** Existing AciteCreatives production frontend is based on Angular 19. Roundtable-specific interfaces and integration remain planned.

### 4.2 Application and API Layer

The application layer connects Angular with backend business services and AI functionality.

**Technology: Google Cloud Run services, with Python and FastAPI for Roundtable APIs.**

Responsibilities:

- Request validation.
- User and role verification.
- Tier-specific workflow management.
- Roundtable lifecycle management.
- Scheduling and booking.
- Payment workflow coordination.
- Access control.
- Session and recording management.
- Communication with the AI orchestration layer.
- Structured JSON request and response handling.

The backend will follow the existing Cloud Run integration pattern.

### 4.3 AI Orchestration Layer

The central intelligence coordination component.

Responsibilities:

- Receive structured roundtable requests.
- Interpret the topic and business context.
- Select relevant agents.
- Construct shared agent context.
- Coordinate agent execution.
- Manage multiple deliberation rounds.
- Track disagreements and unresolved issues.
- Facilitate dynamic agent communication.
- Validate evidence provenance.
- Produce the final synthesis.
- Maintain execution traces.
- Manage agent memory and contextual information.

### 4.4 Agent Layer

The platform uses four permanent core agents.

| Agent | Primary responsibility |
|---|---|
| Strategy Agent | Business strategy, opportunities and strategic options |
| Research Agent | Market, industry and external research |
| Critic Agent | Challenges assumptions, evaluates evidence and identifies gaps |
| Synthesizer Agent | Consolidates deliberations into structured outcomes |

Additional industry-specific agents are selected dynamically according to the roundtable topic.

Potential specialist agents include:

- Marketing and Customer Acquisition.
- Finance and Business Economics.
- Sales and Revenue.
- Operations and Process Improvement.
- Technology and Automation.
- Human Resources.
- Legal and Regulatory Research.
- Industry-specific specialists.

The four core agents remain permanent components of the platform.

### 4.5 Autonomous Agent Architecture

The intended production system treats each AI agent as a dynamic software unit with a specialised responsibility, an LLM connection and access to relevant contextual memory.

Agents must not depend on hardcoded discussion statements or fixed responses.

Their contributions are generated dynamically at runtime.

Target capabilities include:

**A. Independent role execution**

Each agent interprets its assigned responsibility and analyses available information within its scope.

**B. Dynamic decision-making**

Agents determine what additional analysis, information or clarification is needed to fulfil their responsibilities.

**C. Inter-agent communication**

Agents exchange structured messages, findings, evidence, questions and challenges through the orchestration system.

**D. Contextual memory**

Agents maintain access to relevant previous findings, discussion history, business context and approved knowledge.

Memory should support continuity across deliberation rounds and, where appropriate, subsequent sessions.

**E. Adaptive participation**

Agents adapt their contributions based on new findings, challenges, evidence and responses received from other agents.

**F. Runtime collaboration**

Agents may request further analysis, challenge another agent's conclusions or identify the need for additional specialist participation.

**G. Goal-oriented execution**

Each agent works towards the assigned roundtable objective while respecting its defined role and the orchestrator's coordination rules.

The orchestrator acts as the Agent Manager, supervising communication, execution, context sharing and overall discussion progress.

These capabilities define the target architecture. The current prototype implements role-based agents and initial orchestrated LLM execution; full autonomy, persistent contextual memory and adaptive collaboration remain development requirements.

### 4.6 LLM Integration Layer

Provides a provider-independent interface for language model execution.

Responsibilities:

- Model-provider abstraction.
- Prompt execution.
- Structured response handling.
- Model configuration.
- Error handling and retries.
- Usage and execution tracking.

The initial prototype supports:

- Mock LLM provider.
- Google Gemini provider.

Future providers can be integrated without rewriting individual agent implementations.

### 4.7 Research and Evidence Layer

Provides research capabilities and evidence management.

Responsibilities:

- Live internet research.
- Source retrieval and attribution.
- Business-context integration.
- Evidence classification.
- Provenance tracking.
- Contradiction identification.
- Research traceability.

Every material factual claim must distinguish between:

- **Verified fact:** Supported by an identifiable source or approved user-provided information.
- **AI-generated hypothesis:** An analytical inference that has not been independently verified.
- **Validation required:** A claim that requires additional evidence or confirmation.

The system must not fabricate sources or present unsupported hypotheses as verified facts.

### 4.8 Persistence and Memory Layer

Stores platform information, execution records and contextual memory.

Proposed entities:

- Users.
- Business profiles.
- Roundtable requests.
- Business Briefs.
- Agent configurations.
- Agent memory records.
- Agent messages.
- Agent execution records.
- Evidence and source references.
- Deliberation rounds.
- Final outputs.
- Payments and transactions.
- Session schedules.
- Recording metadata.
- Access permissions.

The memory architecture should support:

- Session-level contextual memory.
- Agent-specific working memory.
- Shared roundtable context.
- Retrieval of relevant previous findings.
- Controlled retention and access.
- Separation of private client information.

**Proposed technology: Firebase Authentication and Cloud Firestore, integrated with the existing Firebase environment where appropriate.**

The detailed data model and security rules will be established during implementation.

### 4.9 Infrastructure and Deployment Layer

The Roundtable service will extend the existing AciteCreatives Google Cloud and Firebase infrastructure.

| Component | Intended responsibility |
|---|---|
| Google Cloud Run | Backend service execution |
| Python / FastAPI | Roundtable APIs and AI orchestration |
| Firebase Hosting | Existing Angular application delivery |
| Firebase Authentication | User authentication |
| Cloud Firestore | Application data and contextual memory |
| Cloud Storage | Recording and other file assets |
| Cloud monitoring and logging | Operational visibility |

Existing infrastructure will be reused where appropriate.

Python services will be deployed through Cloud Run rather than requiring a separate frontend application.

Detailed deployment configuration, service boundaries and infrastructure permissions will be established during technical implementation.

---

## 5. Multi-Agent Execution Architecture

### 5.1 Standard Execution Workflow

1. Receive and validate the roundtable request.
2. Identify the service tier.
3. Load approved business context.
4. Select relevant specialist agents.
5. Construct structured agent inputs.
6. Execute specialist analysis.
7. Collect findings and evidence.
8. Pass findings to the Critic Agent.
9. Identify unsupported claims, gaps and disagreements.
10. Allow agents to respond to relevant challenges.
11. Request additional analysis where necessary.
12. Repeat deliberation rounds according to configured rules.
13. Pass accepted findings to the Synthesizer.
14. Generate structured final outputs.
15. Validate output structure and evidence provenance.
16. Store execution records and final deliverables.
17. Return the result through the backend API as structured JSON.

### 5.2 Deliberation Model

The intended production architecture supports autonomous multi-round deliberation.

Each round consists of:

- Specialist analysis.
- Sharing of findings.
- Critical review.
- Inter-agent communication.
- Identification of unresolved issues.
- Additional analysis where necessary.
- Updating contextual memory.

Agents should be able to adapt their subsequent contributions based on the discussion.

The number of rounds and termination conditions should be configurable.

The Synthesizer produces the final consolidated output only after the configured deliberation process is complete.

### 5.3 Evidence Management

Every agent must preserve evidence status and source information when passing findings to another agent.

Requirements:

- Preserve source attribution.
- Identify unsupported claims.
- Maintain uncertainty.
- Surface conflicting evidence.
- Avoid invented citations.
- Distinguish facts from analytical opinions.
- Maintain traceability between findings and originating agents.

---

## 6. Service-Tier Architecture

### 6.1 T1 — Discover

**Service type:** Public sector roundtables.

Workflow:

1. Platform administrators select a sector topic.
2. Administrators schedule the roundtable.
3. Registered users purchase a ticket.
4. Viewing access is granted to eligible ticket holders.
5. The AI orchestration engine executes the roundtable.
6. Users watch the discussion.
7. Recording becomes available on demand.
8. Recording access expires after four months.

Characteristics:

- Public discussion.
- Fixed ticket price per roundtable.
- Four permanent core agents.
- Relevant industry-specific specialists.
- No audience interaction.
- English at launch.
- Indian-language support planned.

### 6.2 T2 — Showcase

**Service type:** Sponsored public sector roundtables.

Workflow:

1. A registered member selects a sector topic.
2. The member commissions and pays for the roundtable.
3. An AI facilitator interviews the member.
4. The system captures the member's business and project context.
5. The AI research and deliberation process focuses on the broader sector topic.
6. The member's named business or project is incorporated as a case study.
7. The platform administers and promotes the sponsored roundtable.
8. The public receives access through the platform's distribution channels.
9. Recording becomes available on demand.
10. Recording access expires after four months.

Characteristics:

- Public sector discussion.
- Member-funded sponsorship.
- Named business or project promotion.
- Sector-wide research and discussion.
- Platform-managed marketing.
- Fixed package price per commissioned roundtable.

Detailed audience access, delivery and interaction workflows remain subject to final product specification.

### 6.3 T3 — Decide

**Service type:** Private business roundtables.

Workflow:

1. Client selects a business topic.
2. AI facilitator conducts a structured onboarding interview.
3. System generates a Business Brief.
4. Client reviews and approves the Business Brief.
5. Client completes payment before generation begins.
6. System generates available live-session slots according to the scheduling workflow.
7. Client selects a slot.
8. AI agents conduct the private roundtable.
9. Client receives secure viewing access.
10. Recording becomes available on demand.
11. Recording access expires after four months.

Characteristics:

- Private and client-specific.
- Four permanent core agents.
- Industry-specific specialist agents.
- Named AI personas with distinct roles and voices.
- Autonomous multi-round deliberation.
- Live viewing and on-demand recording.
- English at launch; Indian languages planned.
- No reuse of private T3 content in public T1 or T2 sessions.

### 6.4 T3 Optional Add-ons

**A. Interactive Roundtable**

Allows the client to participate during deliberation through the AI facilitator.

**B. Comprehensive Business Strategy Package**

An optional separately priced deliverable containing:

- Full business diagnosis.
- Market research.
- Strategic options.
- Financial implications.
- Risks and mitigation measures.
- KPIs.
- 30/60/90-day action plan.
- Implementation roadmap with priorities, responsibilities and measurable milestones.

Neither add-on is included automatically in the standard T3 viewing service.

---

## 7. Security and Privacy Architecture

The platform must enforce clear separation between public and private services.

### Public sessions

T1 and T2 content may be made available through public platform distribution and authorised viewing access.

### Private sessions

T3 content must be accessible only to:

- The commissioning client and authorised participants.
- Platform administrators with appropriate permissions.

Requirements:

- Role-based access control.
- Secure authentication.
- Session-specific access permissions.
- Secure recording access.
- Protection of business information.
- Separation of private client data.
- Audit logging.
- No reuse of T3 content for public sessions.

Agent memory and shared context must respect the same privacy boundaries.

Firebase security rules and backend authorization must enforce the relevant access restrictions.

---

## 8. Proposed Technology Stack

| Layer | Technology |
|---|---|
| Existing production frontend | Angular 19 |
| Roundtable frontend | Angular 19 standalone architecture |
| Frontend styling | Tailwind CSS v4 |
| Frontend/backend communication | REST APIs, JSON |
| Cloud backend infrastructure | Google Cloud Run |
| Roundtable backend | Python, FastAPI |
| Data validation | Pydantic |
| AI orchestration | Custom Python multi-agent framework |
| Agent memory | Firestore-backed contextual memory |
| LLM integration | Provider-neutral adapter |
| Initial LLM providers | Mock, Google Gemini |
| Authentication | Firebase Authentication |
| Persistence | Cloud Firestore |
| Frontend hosting | Firebase Hosting |
| Recording storage | Cloud Storage |
| Testing | Pytest |
| API documentation | FastAPI Swagger/OpenAPI |
| Monitoring | Google Cloud monitoring and logging |

The existing AciteCreatives platform provides the production integration baseline. Roundtable-specific services will extend this architecture.

---

## 9. Current Prototype Implementation

The GitHub repository contains the initial working backend prototype.

### Implemented components

- FastAPI application.
- Provider-neutral LLM interface.
- Mock and Gemini providers.
- Base agent interface.
- Strategy Agent.
- Research Agent.
- Critic Agent.
- Synthesizer Agent.
- Roundtable Orchestrator.
- Structured Pydantic models.
- Evidence classification.
- Basic evidence provenance validation.
- API tests.
- Orchestration tests.

### Current execution sequence

Strategy Agent and Research Agent execute first.

Their outputs are passed to the Critic Agent.

The Critic's findings and specialist outputs are passed to the Synthesizer Agent.

### Current limitations

The prototype does not yet implement:

- Full autonomous multi-round deliberation.
- Persistent agent memory.
- Dynamic inter-agent communication beyond the orchestrated execution flow.
- Live internet research integration.
- Production-grade source verification.
- Dynamic specialist-agent discovery.
- Persistent session storage.
- Production Firebase integration.
- User authentication.
- Payment processing.
- Booking and scheduling.
- Recording generation and playback.
- Live voice or video interaction.
- Roundtable integration into the existing Angular frontend.
- T1, T2 and T3 commercial workflows.

The prototype demonstrates the initial orchestration concept, not a production-ready platform.

---

## 10. API Architecture

The backend exposes REST APIs through FastAPI.

Roundtable-specific APIs will be deployed as Cloud Run services and consumed by the existing Angular application through structured JSON requests and responses.

Initial responsibilities include:

- Health checks.
- Roundtable execution.
- Structured request validation.
- Agent execution.
- Structured result delivery.

Future API groups should include:

- Authentication and users.
- Business profiles.
- Roundtable commissioning.
- Business Brief generation and approval.
- Agent configuration.
- Agent communication and memory.
- Roundtable execution and monitoring.
- Scheduling and bookings.
- Payments and invoices.
- Live-session access.
- Recording management.
- Administrative operations.

Detailed endpoint definitions, schemas, authentication requirements and error contracts will be maintained in `API_SPECIFICATION.md`.

---

## 11. Testing and Quality Assurance

Testing must cover:

- Agent input and output validation.
- Agent execution.
- Orchestration sequence.
- Agent communication.
- Contextual memory and retrieval.
- Autonomous decision-making.
- Evidence classification.
- Evidence provenance.
- Multi-round deliberation.
- Failure handling.
- API request and response contracts.
- Angular and backend integration.
- JSON request and response compatibility.
- Cloud Run service integration.
- Access control.
- Public/private data separation.
- Payment and booking workflows.
- Recording access and expiry.
- End-to-end tier workflows.

All critical workflows must have automated acceptance tests.

Existing AciteCreatives production services must remain operational during Roundtable integration.

---

## 12. Development Strategy

The existing AciteCreatives production application and the Roundtable backend prototype are the starting points.

The complete commercial Roundtable service is intended to be developed through a structured software engineering engagement.

Development should be divided into independently testable phases with:

- Defined requirements.
- Architecture and interface specifications.
- Integration with the existing Angular application.
- Cloud Run backend service implementation.
- Python agent and orchestration implementation.
- Automated tests.
- Acceptance criteria.
- Technical documentation.
- Source-code handover.

The detailed product requirements, API specifications and acceptance criteria will govern implementation.

---

## 13. Future Architecture Evolution

Potential future capabilities include:

- Additional LLM providers.
- Multilingual agents and voice generation.
- More industry-specific specialist agents.
- Advanced research integrations.
- Agent performance evaluation.
- Facilitator-led human participation.
- Business knowledge-base integration.
- Usage metering and commercial analytics.
- Advanced recording and presentation capabilities.
- Enterprise and multi-tenant support.

The architecture should allow these capabilities to be added without redesigning the existing AciteCreatives application or the core Roundtable orchestration engine.