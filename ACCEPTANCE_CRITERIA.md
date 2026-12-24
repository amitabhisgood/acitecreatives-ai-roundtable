# Acceptance Criteria — AciteCreatives AI Roundtable

## 1. Purpose

This document defines measurable acceptance conditions for the development and delivery of the AciteCreatives AI Roundtable platform.

A feature is accepted only when its stated criteria pass testing and the corresponding evidence is provided.

The platform has three service tiers:

- **T1 — Discover:** Paid access to public AI roundtables.
- **T2 — Showcase:** Sponsored public roundtables featuring a member's business or project.
- **T3 — Decide:** Private, commissioned AI roundtables for individual clients.

The current Python prototype demonstrates an initial multi-agent backend. It is not a production implementation of the requirements below.

## 2. Acceptance Rules

Each requirement must be classified as:

- **Must:** Required for acceptance of the relevant release.
- **Should:** Expected unless explicitly deferred and approved.
- **TBD:** Requires a product or commercial decision before implementation.

A feature is accepted when:

1. Its functional requirements pass the agreed test cases.
2. Invalid inputs and expected failure scenarios are handled.
3. Data access and privacy rules are verified.
4. Relevant automated tests pass.
5. Documentation and operating instructions are delivered.
6. No unresolved critical or high-severity defects remain.

The development team must provide test results and a demonstration for each major milestone.

## 3. Core Platform Acceptance Criteria

### 3.1 User Accounts and Access

- Users can register, sign in, sign out and recover account access.
- Authenticated users can access their dashboard.
- Access to paid or private services is restricted to eligible users.
- User roles and permissions are enforced on the backend, not merely hidden in the interface.
- Platform administrators have appropriate management access.
- Unauthorized access attempts are rejected.

**Acceptance test:** Attempt to access a restricted resource using an unauthenticated account and an account without the required permission. Both attempts must be denied.

### 3.2 Payments

- The platform supports payment collection for applicable T1, T2 and T3 services.
- Payment status is recorded and associated with the correct user and order.
- A successful payment unlocks the relevant service according to its access rules.
- Failed, cancelled and pending payments are handled without incorrectly granting access.
- Payment confirmations and receipts are available to the user.
- Payment records are available to authorized administrators.

**Acceptance test:** Verify successful, failed, cancelled and duplicate payment scenarios.

**TBD:** Payment gateway, pricing, taxes, invoicing and refund configuration.

### 3.3 AI Agent Engine

The platform must support:

- Four permanent core agents:
  - Strategy Agent
  - Research Agent
  - Critic Agent
  - Synthesizer Agent
- Additional industry-specific specialist agents.
- Defined responsibilities and structured inputs and outputs for each agent.
- Multi-round deliberation, including review and challenge of earlier findings.
- Consolidation of agent outputs into a final synthesis.
- Configurable agent composition according to the service tier and topic.

**Acceptance tests:**

- Each core agent can be invoked and returns a valid structured response.
- Specialist agents can be added without rewriting the core orchestration logic.
- Agent outputs are passed to subsequent agents correctly.
- The Critic can identify unsupported claims, contradictions and gaps.
- The Synthesizer produces a consolidated result from the deliberation.
- Agent failures are logged and handled without silently producing an incomplete result.

### 3.4 Evidence and Research Integrity

- External factual claims include identifiable source references.
- AI-generated hypotheses and assumptions are explicitly labelled.
- Claims requiring further validation are identified.
- Evidence provenance is retained through the agent workflow.
- Agents must not invent sources or present unsupported hypotheses as verified facts.
- Material recommendations and conclusions must have supporting evidence or be clearly marked as requiring validation.
- Research scope can account for local, national and global relevance.

**Acceptance tests:**

- Submit a sourced factual claim and verify that its source reference is retained.
- Submit an unsupported claim and verify that it is not automatically classified as verified.
- Submit an AI-generated hypothesis and verify that its status remains identifiable in the final synthesis.
- Verify that missing or invalid source information is flagged.

### 3.5 AI Provider Integration

- The platform uses a provider-neutral LLM integration layer.
- AI providers and models can be configured without rewriting agent logic.
- API failures, timeouts and rate limits are handled.
- Provider credentials are stored securely and are not exposed to users.
- Mock mode is available for development and automated testing.

**Acceptance test:** Run the same agent workflow using mock and configured live providers without changing the agent implementation.

## 4. T1 — Discover Acceptance Criteria

### 4.1 Roundtable Creation

- Platform administrators can create and schedule public roundtables.
- Each roundtable has a topic, scheduled session details and ticket price.
- Published roundtables are visible to registered users.
- Roundtable details are available before ticket purchase.

### 4.2 Registration and Ticketing

- Registered users can purchase a ticket for an individual roundtable.
- Each successful purchase is associated with the correct user and roundtable.
- Users without a valid ticket cannot access the viewing session or recording.
- Ticket access is restricted to the relevant roundtable.

### 4.3 Roundtable Presentation

- A roundtable uses four permanent core agents and relevant industry-specific specialists.
- Agents have identifiable names, roles and distinct voices.
- The discussion follows the agreed multi-agent deliberation format.
- Audience members have viewing access only.
- Audience members cannot interrupt or participate in the discussion.

### 4.4 Recording

- The platform makes the roundtable recording available on demand.
- Only eligible ticket holders can access the recording.
- Recording access remains available for four months.
- Access expires according to the configured recording policy.

**Acceptance tests:**

- A registered user can purchase and view an eligible roundtable.
- A user without a ticket is denied access.
- An eligible user can access the recording.
- An ineligible user cannot access the recording.
- Recording access expires according to the configured policy.

**TBD:** Ticket price, announcement lead time and exact recording-access start and expiry rules.

## 5. T2 — Showcase Acceptance Criteria

### 5.1 Commissioning

- A registered member can select a sector or topic for a sponsored public roundtable.
- The member can submit information about their business or project.
- The AI facilitator conducts a structured interview to understand the member's interests and project.
- The collected information is available to the roundtable preparation workflow.

### 5.2 Sector-Based Discussion

- The roundtable focuses on the selected sector or broader industry topic.
- The member's business or project is incorporated as a relevant case study.
- The member's business or project is explicitly identified and promoted during the public roundtable.
- The discussion is not represented as a private consultation.

### 5.3 Promotion and Administration

- Platform administrators can manage the sponsored roundtable.
- The platform can promote the roundtable and featured member through its available marketing channels.
- Relevant publication and promotional information is available to administrators.

### 5.4 Recording

- The recording is available on demand for four months.
- Access follows the publication and viewing rules configured for T2.

**Acceptance tests:**

- A member can submit a sponsored roundtable request.
- The facilitator interview captures the required project information.
- The generated roundtable incorporates the selected sector and the member's project.
- The member's business or project is explicitly identified in the published session.
- The recording is accessible according to the configured policy.

**TBD:** Package price, agent composition, deliberation format, public viewing mechanism, audience interaction, live versus recorded delivery, language and sponsor approval workflow.

## 6. T3 — Decide Acceptance Criteria

### 6.1 Commissioning and Onboarding

- A registered user can commission a private roundtable on a topic of their choice.
- The AI facilitator conducts structured onboarding using predefined questions.
- The system produces a Business Brief from the collected information.
- The client can review and correct the Business Brief.
- The client must approve the Business Brief before agent deliberation begins.
- The approved Business Brief is supplied as structured context to the agent engine.

**Acceptance test:** Submit a commissioning request, complete onboarding, review the Business Brief, make corrections and approve it. Verify that the approved version is passed to the agents.

### 6.2 Scheduling and Payment

- The platform presents the applicable T3 price before purchase.
- Full payment is required before roundtable generation begins.
- Available live-session slots are generated automatically according to configured availability.
- The client can select an available slot.
- Confirmed sessions appear in the client's dashboard.
- Payment and session status remain consistent.

**Acceptance test:** Verify that generation cannot begin without successful payment and that unavailable slots cannot be selected.

**TBD:** Exact sequencing of Business Brief approval, payment and slot generation; slot duration; availability rules and scheduling constraints.

### 6.3 Private Deliberation

- The four permanent core agents participate in the roundtable.
- Relevant industry-specific specialists can be included.
- Agents deliberate through multiple rounds.
- Agents can review, challenge and refine one another's findings.
- Research incorporates relevant model knowledge, client-provided information and live internet research.
- External research sources are attributed.
- The final synthesis reflects the approved Business Brief and deliberation outputs.

### 6.4 Viewing and Recording

- The client can access the private roundtable through a secure viewing link and dashboard.
- The session supports live viewing.
- An on-demand recording is made available.
- Recording access remains available for four months.
- The typical session duration is approximately 15–20 minutes.
- Agents have identifiable personas, distinct roles and distinct voices.

**Acceptance test:** Verify that the commissioning client can view the session and recording, while an unrelated registered user cannot access either.

### 6.5 Privacy and Confidentiality

- T3 roundtables are private to the commissioning client.
- Authorized platform administrators may access sessions for operational purposes.
- Private T3 content must not be reused in public T1 or T2 roundtables.
- Access to private session data is permission-controlled.
- Private client data is protected during storage and transmission.

**Acceptance test:** Attempt to access a T3 session using another client's account and verify that access is denied. Verify that T3 content is excluded from public roundtable inputs.

### 6.6 Rescheduling and Cancellation

- Clients can request rescheduling according to the configured policy.
- Once generation begins, cancellation and refunds are not permitted.
- Rescheduling is supported subject to the configured rules.

**TBD:** Rescheduling notice period, permitted frequency and operational rules.

## 7. T3 Optional Paid Add-ons

### 7.1 Interactive Roundtable

- The client can purchase interactive participation as a separate add-on.
- The facilitator enables structured client interaction during agent deliberation.
- Client contributions are passed to the relevant agents as discussion context.
- The interaction is recorded as part of the session where recording is enabled.
- This capability is not included in the standard T3 package.

**Acceptance test:** Verify that the interaction capability is available only when the add-on has been purchased.

### 7.2 Comprehensive Business Strategy Package

This is a separately priced optional add-on.

The delivered package must include:

- Full business diagnosis.
- Market research.
- Strategic options.
- Financial implications.
- Risks and dependencies.
- Key performance indicators (KPIs).
- 30/60/90-day action plan.
- Implementation roadmap.
- Priorities and responsibilities.
- Measurable milestones.

**Acceptance test:** Verify that the delivered package contains every listed component and that recommendations are traceable to supporting evidence or clearly labelled assumptions.

## 8. User Interface and Experience

- The platform provides a consistent interface across desktop and mobile screen sizes.
- Users can access their dashboard and relevant services.
- Service status, payment status and session details are clearly displayed.
- Users receive appropriate confirmations for important actions.
- Forms validate required fields and provide understandable error messages.
- Loading, empty, success and failure states are handled.

**Acceptance test:** Execute the main user journeys on supported desktop and mobile browsers.

## 9. Administration

Authorized administrators must be able to:

- Manage users and access permissions.
- Create and schedule T1 roundtables.
- Manage T2 sponsored roundtable requests.
- Monitor T3 commissioning and session status.
- View relevant payment and booking records.
- Manage recordings and access policies.
- Configure agent and model settings.
- Review system errors and operational logs.

**Acceptance test:** Verify each administrative function using an authorized administrator account and confirm that ordinary users cannot access administrative functions.

## 10. Security, Reliability and Performance

### Security

- Authentication and authorization are enforced server-side.
- API credentials and secrets are not exposed in client-side code.
- Private user and session data are protected.
- Input validation is implemented for all public APIs.
- Administrative operations are permission-controlled.
- Relevant security and administrative events are logged.

### Reliability

- API errors are handled with meaningful responses.
- Failed agent executions are recorded.
- Interrupted workflows can be identified and recovered according to the agreed recovery policy.
- Duplicate payment notifications do not create duplicate entitlements.
- Data consistency is maintained across payment, booking and session states.

### Performance

- Main user journeys meet agreed response-time targets.
- AI execution progress and delays are communicated to users.
- Long-running processes do not block unrelated user operations.
- The system supports the agreed concurrent-user and session capacity.

**TBD:** Numerical response-time, uptime, concurrency, recovery and retention targets must be agreed before performance acceptance.

## 11. Testing and Quality Assurance

The development team must deliver:

- Automated unit tests for core services and agent components.
- Integration tests for API, database, payment and AI-provider workflows.
- End-to-end tests for T1, T2 and T3 user journeys.
- Access-control and privacy tests.
- Failure-handling tests.
- Responsive UI tests.
- Test execution reports.
- A list of known defects and deferred requirements.

**Minimum acceptance condition:** All agreed critical-path tests pass, and no unresolved critical or high-severity defects remain.

## 12. Documentation and Handover

The development team must deliver:

- Complete source code.
- Architecture and deployment documentation.
- API documentation.
- Database schema and data model documentation.
- Agent configuration and orchestration documentation.
- Environment-variable and configuration instructions.
- Setup and deployment instructions.
- Automated test suite and test reports.
- Administrator operating guide.
- User-facing instructions.
- Known limitations and outstanding issues.
- Source-code repository access and required deployment credentials transferred securely.

The platform must be deployable from the delivered source code and documentation in the agreed target environment.

## 13. Release Acceptance Milestones

| Milestone | Acceptance condition |
|---|---|
| M1 — Foundation | Authentication, roles, database, core APIs and deployment foundation pass tests. |
| M2 — AI Engine | Core agents, specialist-agent support, multi-round orchestration and evidence handling pass tests. |
| M3 — T1 | Public roundtable creation, ticketing, viewing and recording access pass tests. |
| M4 — T2 | Sponsored roundtable commissioning, project integration, promotion workflow and recording access pass tests. |
| M5 — T3 | Private commissioning, Business Brief approval, payment, scheduling, deliberation, viewing and recording pass tests. |
| M6 — Add-ons | Interactive participation and Comprehensive Business Strategy Package pass their respective tests. |
| M7 — Production Handover | Security, performance, documentation, deployment and handover requirements are accepted. |

Milestones may be delivered in a different sequence if agreed in the development plan.

## 14. Final Acceptance

The platform is considered ready for final acceptance when:

1. All agreed Must requirements are implemented.
2. T1, T2 and T3 critical user journeys pass end-to-end testing.
3. AI agent orchestration and evidence-handling requirements pass testing.
4. Security and privacy requirements pass verification.
5. No unresolved critical or high-severity defects remain.
6. Required documentation and source code are delivered.
7. The platform is successfully deployed in the agreed production environment.
8. The client has reviewed and approved the final demonstration and test report.

Any deferred requirements, exclusions or outstanding TBD decisions must be documented and agreed in writing before final acceptance.