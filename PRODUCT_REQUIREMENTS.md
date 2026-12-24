# AciteCreatives AI Roundtable — Product Requirements Document (PRD)

**Document Type:** Product Requirements Specification  
**Version:** 1.0  
**Status:** Initial Product Baseline  
**Product:** AciteCreatives AI Roundtable  
**Target Market:** Indian MSMEs

---

# 1. Product Overview

AciteCreatives AI Roundtable is a multi-agent AI business intelligence and decision-support platform designed to help businesses examine challenges, explore opportunities, evaluate strategic options and make better-informed decisions.

The platform brings together specialised AI agents with different professional roles to conduct structured research, analysis, critical review and synthesis.

Unlike a conventional chatbot, the platform simulates a structured expert roundtable in which multiple AI personas contribute, challenge assumptions and collaborate towards a consolidated outcome.

The platform offers three distinct services:

| Tier | Name | Service Model |
|---|---|---|
| T1 | Discover | Public, ticketed sector roundtables |
| T2 | Showcase | Sponsored public sector roundtables |
| T3 | Decide | Private, commissioned business roundtables |

All three services use a shared AI orchestration engine with tier-specific workflows, permissions and commercial arrangements.

# 2. Product Objectives

1. Provide MSMEs access to structured AI-powered business intelligence.
2. Enable multi-perspective analysis through specialised AI agents.
3. Provide sector-level knowledge through public roundtables.
4. Offer sponsored visibility to businesses through T2.
5. Provide private, business-specific decision support through T3.
6. Maintain evidence attribution and distinguish facts from AI-generated hypotheses.
7. Build an extensible platform supporting multiple industries and languages.
8. Establish a commercially viable service model through tickets, sponsorships and premium commissions.

# 3. Target Users

## 3.1 Public Members

Registered users interested in watching sector discussions and business intelligence sessions.

Primary service: T1.

## 3.2 Sponsored Members

Registered entrepreneurs or business representatives who want to commission a public sector discussion featuring their business or project.

Primary service: T2.

## 3.3 Private Business Clients

Business owners, founders, management teams and decision-makers seeking private analysis of business challenges.

Primary service: T3.

## 3.4 Platform Administrators

AciteCreatives administrators responsible for:

- User management.
- Roundtable topics and schedules.
- Sponsored content administration.
- Payments and commercial operations.
- Access management.
- Platform marketing.
- Content and recording administration.
- Operational monitoring.

# 4. T1 — Discover

## 4.1 Service Definition

T1 provides public, AI-led discussions on business opportunities, challenges and developments across selected MSME sectors.

The objective is to make structured business intelligence accessible to registered members through individual ticketed roundtables.

## 4.2 Topic and Scheduling

- Platform administrators select the topics.
- Administrators decide the roundtable schedule.
- Topics and schedules are announced in advance.
- A viewing link is distributed to registered users who have purchased tickets.

## 4.3 Registration and Access

- Users must register on the platform.
- Each roundtable requires a separate paid ticket.
- Only eligible ticket holders receive viewing access.
- Audience participation is not included.

## 4.4 AI Roundtable Composition

Each roundtable includes:

**Four permanent core agents:**

1. Strategy Agent.
2. Research Agent.
3. Critic Agent.
4. Synthesizer Agent.

Relevant industry-specific specialist agents are added according to the topic.

The roundtable follows the common multi-agent deliberation protocol.

## 4.5 Delivery

- Public viewing.
- Named AI personas.
- Distinct agent roles and voices.
- English language at launch.
- Indian-language support planned for future releases.
- On-demand recording available for four months.

## 4.6 Commercial Model

- Fixed ticket price per roundtable.
- Each roundtable is independently ticketed.
- Actual ticket price: TBD.

## 4.7 T1 Functional Requirements

- T1-FR-01: Administrators can create roundtable topics.
- T1-FR-02: Administrators can schedule roundtables.
- T1-FR-03: Registered users can purchase tickets.
- T1-FR-04: The system validates ticket eligibility.
- T1-FR-05: The system provides authorised viewing access.
- T1-FR-06: The AI engine executes the configured agent roundtable.
- T1-FR-07: The system supports live viewing.
- T1-FR-08: The system makes recordings available on demand.
- T1-FR-09: Recording access expires after four months.
- T1-FR-10: Administrators can manage topics, schedules and recordings.

# 5. T2 — Showcase

## 5.1 Service Definition

T2 is a sponsored public sector roundtable commissioned by a registered member.

The discussion focuses on a broader industry or sector topic. The commissioning member's named business or project is incorporated into the discussion as a relevant case study.

The service combines sector-level business intelligence with public visibility and promotion for the sponsoring member.

## 5.2 Commissioning Process

1. A registered member selects a sector topic.
2. The member commissions the sponsored roundtable.
3. The member completes the required payment.
4. An AI facilitator interviews the member.
5. The facilitator gathers information about the member's interests, business and project.
6. The information is structured for the roundtable.
7. The research and discussion focus on the broader sector.
8. The member's named business or project is incorporated as a case study.
9. The platform administers and promotes the roundtable.

## 5.3 Public Presentation

- The roundtable is public.
- The sponsoring member's business or project is explicitly named.
- The business or project is presented as a relevant sector case study.
- The platform manages marketing and promotional activities.
- Promotion takes place through all available platform marketing channels.

## 5.4 Recording

- Recording is available on demand.
- Recording access lasts four months.

## 5.5 Commercial Model

- Fixed package price per commissioned roundtable.
- Actual package price: TBD.
- The commissioning member pays for the sponsored roundtable.

## 5.6 T2 Functional Requirements

- T2-FR-01: Registered members can commission sponsored roundtables.
- T2-FR-02: Members can select sector topics.
- T2-FR-03: The system provides an AI facilitator interview.
- T2-FR-04: Member business and project information is captured.
- T2-FR-05: The system structures the submitted information for agent use.
- T2-FR-06: Research focuses on the broader sector.
- T2-FR-07: The member's named business or project is incorporated as a case study.
- T2-FR-08: The platform supports sponsored roundtable administration.
- T2-FR-09: The platform supports promotional workflows across available marketing channels.
- T2-FR-10: The system supports public viewing.
- T2-FR-11: The system provides on-demand recording.
- T2-FR-12: Recording access expires after four months.

## 5.7 T2 Requirements Requiring Further Definition

- Public viewing and distribution mechanism.
- Live versus pre-recorded delivery.
- Exact agent composition and deliberation format.
- Audience interaction policy.
- Publication and sponsor approval workflow.
- Language options.
- Exact package pricing.

# 6. T3 — Decide

## 6.1 Service Definition

T3 is a private, premium AI business roundtable commissioned by an individual business client.

The client selects a business topic or challenge. The platform conducts a structured onboarding interview, prepares a Business Brief and uses the approved brief to guide the multi-agent roundtable.

The standard T3 service is primarily a private roundtable viewing experience.

Client participation and comprehensive written business strategy are optional, separately priced add-ons.

## 6.2 Client Commissioning

1. Client registers and accesses the platform.
2. Client selects a business topic or challenge.
3. Client provides initial information.
4. AI facilitator conducts a structured onboarding interview.
5. The facilitator asks predefined questions to collect relevant business information.
6. The system generates a structured Business Brief.
7. Client reviews the Business Brief.
8. Client corrects or supplements the information where necessary.
9. Client approves the final Business Brief.

The approved Business Brief becomes the primary business context for the AI agents.

## 6.3 Business Brief Requirements

The Business Brief should capture relevant information, including:

- Business identity.
- Industry and sector.
- Business model.
- Products and services.
- Target customers.
- Geography and markets.
- Current business situation.
- Main challenges.
- Objectives.
- Constraints.
- Relevant financial and operational information.
- Client's expectations from the roundtable.

The facilitator should ask relevant questions based on the client's business and selected topic.

The interview must not be limited to generic questions when more specific information is required.

## 6.4 Agent Composition

Every T3 roundtable includes four permanent core agents:

1. Strategy Agent.
2. Research Agent.
3. Critic Agent.
4. Synthesizer Agent.

Relevant industry-specific specialist agents are selected dynamically.

Agents must conduct multiple rounds of deliberation, reviewing and challenging one another before final synthesis.

## 6.5 Research Requirements

Research may cover:

- Local markets.
- National markets.
- Global markets.
- Industry trends.
- Competitors.
- Customer behaviour.
- Business opportunities.
- Relevant regulations.
- Technology and operational developments.

The client can specify or override the geographical research scope.

The system should prioritise geographical relevance to the business problem.

Research combines:

- Approved client-supplied information.
- Existing model knowledge.
- Live internet research.

External factual claims must have identifiable source attribution.

AI-generated hypotheses and assumptions must be explicitly classified.

Material recommendations and conclusions must have supporting evidence or clearly identified validation requirements.

## 6.6 Roundtable Experience

- Private client-specific session.
- Named AI personas.
- Distinct agent roles and voices.
- Multiple rounds of deliberation.
- Live viewing option.
- On-demand recording.
- Typical duration: 15–20 minutes.
- English at launch.
- Indian-language support planned.

The session must be accessible through a secure viewing link and the client's dashboard.

## 6.7 Scheduling and Payment

The commercial and scheduling workflow must enforce:

- Client approval of the Business Brief.
- Full payment before generation begins.
- Automatic generation of available live-session slots after payment and topic submission.
- Client selection from the generated available slots.

The exact technical sequencing of Business Brief approval, payment and slot generation must be finalised in the implementation workflow.

## 6.8 Privacy

- T3 sessions are strictly private.
- Access is limited to the commissioning client and authorised participants.
- Platform administrators may access sessions for administration.
- T3 content must not be reused in public T1 or T2 roundtables.
- Client business information must remain protected.

## 6.9 Recording

- On-demand recording is included in the standard service.
- Recording access lasts four months.
- Access is provided through the client's dashboard and secure viewing link.

## 6.10 Cancellation and Rescheduling

- No cancellation or refund once generation begins.
- Rescheduling is permitted.
- Detailed rescheduling limits and operational rules remain to be specified.

## 6.11 T3 Commercial Model

T3 uses a base roundtable price plus separately priced optional add-ons.

The actual base price and add-on prices are TBD.

# 7. T3 Optional Add-ons

## 7.1 Add-on A — Interactive Roundtable

### Purpose

Allows the client to participate during agent deliberation.

### Functional Requirements

- The client can submit contributions during the session.
- An AI facilitator manages client interaction.
- Relevant client input is shared with the appropriate agents.
- Agents can incorporate the new information into their analysis.
- The discussion remains structured and moderated.

This add-on is optional and separately charged.

## 7.2 Add-on B — Comprehensive Business Strategy Package

### Purpose

Provides a comprehensive written business diagnosis and strategic implementation package in addition to the standard private roundtable viewing service.

### Required Deliverables

1. Full business diagnosis.
2. Market research.
3. Strategic options.
4. Financial implications.
5. Risks and mitigation measures.
6. Key performance indicators.
7. 30/60/90-day action plan.
8. Implementation roadmap.

The implementation roadmap must include:

- Priorities.
- Responsibilities.
- Measurable milestones.
- Suggested implementation sequence.

This add-on is optional and separately charged.

# 8. Common AI Engine Requirements

All three service tiers use a shared multi-agent orchestration engine.

## 8.1 Permanent Agents

- Strategy Agent.
- Research Agent.
- Critic Agent.
- Synthesizer Agent.

## 8.2 Specialist Agents

The system dynamically selects industry-specific agents according to:

- Industry.
- Topic.
- Business challenge.
- Research requirements.
- Required expertise.

## 8.3 Deliberation

- Agents work within assigned responsibilities.
- Findings are shared through structured inputs and outputs.
- Critic challenges assumptions and identifies gaps.
- Additional analysis can be requested.
- Multiple deliberation rounds are supported.
- Unresolved disagreements are preserved.
- Synthesizer produces the final consolidated outcome.

## 8.4 Evidence Classification

Every material evidence item must be classified as one of:

- `verified_fact`
- `ai_generated_hypothesis`
- `requires_validation`

The platform must preserve source attribution and evidence provenance across agent execution.

## 8.5 LLM Provider Independence

The platform must support a provider-neutral LLM integration architecture.

The initial prototype supports Mock and Gemini providers.

Additional providers should be integrable without changing individual agent business logic.

# 9. User and Administrator Requirements

## 9.1 Member Account

Users should be able to:

- Register and authenticate.
- Manage their profiles.
- Browse available public roundtables.
- Purchase T1 tickets.
- Commission T2 roundtables.
- Commission T3 roundtables.
- Review Business Briefs.
- Manage bookings.
- Access authorised recordings.
- View their transaction and session history.

## 9.2 Administrator Account

Administrators should be able to:

- Manage registered users.
- Create and schedule T1 sessions.
- Manage T2 commissions and sponsored sessions.
- Manage T3 commissions.
- Monitor AI execution.
- Manage viewing access.
- Manage recordings.
- Manage payments and refunds where applicable.
- Manage promotional workflows.
- Review operational reports.

Detailed permissions will be defined in the technical specification.

# 10. Non-Functional Requirements

## 10.1 Security

- Secure authentication.
- Role-based access controls.
- Private session isolation.
- Protected business information.
- Secure recording access.
- Audit trails for important operations.

## 10.2 Reliability

- Configurable agent retries.
- Execution timeouts.
- Failure tracking.
- Partial-result preservation.
- Clear session completion status.

## 10.3 Scalability

- Modular backend services.
- Independently configurable agents.
- Provider-neutral LLM integration.
- Scalable execution and storage.
- Support for multiple concurrent sessions.

## 10.4 Maintainability

- Documented APIs.
- Structured data models.
- Automated tests.
- Clear separation of business logic and infrastructure.
- Version-controlled source code.

## 10.5 Usability

- Responsive web interface.
- Simple commissioning workflows.
- Clear payment and booking steps.
- Easy access to live sessions and recordings.
- Clear presentation of AI personas and their contributions.

# 11. Proposed Technology Stack

| Component | Proposed technology |
|---|---|
| Frontend | Angular and Tailwind CSS |
| Backend | Python and FastAPI |
| AI orchestration | Custom multi-agent framework |
| LLM integration | Provider-neutral adapter |
| Initial LLM providers | Mock and Gemini |
| Authentication | Firebase Authentication |
| Database | Firestore |
| Automated testing | Pytest |
| Backend deployment | Google Cloud Run |
| Frontend hosting | Firebase Hosting |
| Recording storage | Cloud storage |

Final technology choices are subject to technical review.

# 12. Product Acceptance Principles

A service tier will be considered ready for release only when:

1. Its complete user workflow is implemented.
2. Its access and permission rules are enforced.
3. Required AI agents execute successfully.
4. Required outputs meet the defined specifications.
5. Evidence attribution is preserved.
6. Payment and scheduling workflows operate correctly where applicable.
7. Recording and access-expiry rules are implemented.
8. Automated tests pass.
9. Security and privacy requirements are satisfied.
10. Technical documentation and deployment instructions are delivered.

Detailed testable acceptance criteria will be maintained separately in `ACCEPTANCE_CRITERIA.md`.

# 13. Outstanding Product Decisions

The following decisions remain open and must be resolved before the corresponding production features are implemented.

| Area | Outstanding decision |
|---|---|
| T1 pricing | Fixed ticket amount |
| T1 scheduling | Advance announcement period |
| T1 recording | Exact four-month access start and expiry rules |
| T2 pricing | Sponsored package amount |
| T2 delivery | Live, recorded or combined delivery |
| T2 access | Public viewing and distribution mechanism |
| T2 agents | Exact composition and deliberation format |
| T2 interaction | Audience participation policy |
| T2 approval | Sponsor review and publication process |
| T2 language | Initial language options |
| T3 pricing | Base roundtable price |
| T3 add-ons | Separate prices for both add-ons |
| T3 scheduling | Slot duration and availability rules |
| T3 workflow | Exact sequencing of approval, payment and slot generation |
| T3 rescheduling | Permitted frequency and notice period |
| Recording | Exact access start and expiry policy |
| Payments | Payment gateway, invoices and transaction handling |
| Administration | Detailed roles and permissions |
| Platform | Final hosting, storage and operational architecture |

These items should be resolved through product decisions before implementation commitments are finalised.

# 14. Product Development Priorities

The recommended implementation sequence is:

**Priority 1 — Core AI Engine**
- Multi-agent orchestration.
- Specialist-agent selection.
- Multi-round deliberation.
- Live research.
- Evidence provenance.
- Structured synthesis.

**Priority 2 — Platform Foundation**
- Authentication.
- Business profiles.
- Persistence.
- APIs.
- Role-based access control.

**Priority 3 — T1**
- Public roundtable management.
- Ticketing.
- Viewing and recordings.

**Priority 4 — T2**
- Sponsored commissioning.
- Facilitator interview.
- Sector research and case study.
- Public distribution and promotion.

**Priority 5 — T3**
- Private commissioning.
- Business Brief.
- Payment and scheduling.
- Private viewing and recordings.

**Priority 6 — Premium T3 Services**
- Interactive Roundtable.
- Comprehensive Business Strategy Package.

**Priority 7 — Production Readiness**
- Frontend completion.
- Security.
- Quality assurance.
- Deployment.
- Monitoring and maintenance.

# 15. Development and Handover

The existing GitHub repository represents the initial working backend prototype and technical foundation.

The complete commercial platform is intended to be developed through a structured software engineering engagement.

The development team is expected to deliver:

- Finalised requirements and technical specifications.
- Complete backend and frontend implementation.
- AI orchestration and research integrations.
- Database and persistence implementation.
- Authentication and access management.
- Payment and scheduling integrations.
- Recording and viewing functionality.
- Automated testing.
- Deployment configuration.
- Technical documentation.
- Complete source-code handover.

Implementation must follow the approved product requirements, architecture, agent protocol and acceptance criteria.

---

**Document status:** Initial product requirements baseline.  
**Related documents:** `ARCHITECTURE.md`, `AGENT_PROTOCOL.md`, `ROADMAP.md`, `ACCEPTANCE_CRITERIA.md`, `ALIGNERR_HANDOFF.md`.