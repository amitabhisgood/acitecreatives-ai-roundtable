# AciteCreatives AI Roundtable — Agent Communication and Orchestration Protocol

## 1. Purpose

This document defines the communication, execution, collaboration, memory and evidence-handling standards for AI agents operating within the AciteCreatives AI Roundtable platform.

The protocol ensures that agents operate as specialised, autonomous software units, collaborate dynamically, challenge assumptions, adapt their analysis and produce traceable outcomes.

It applies to T1, T2 and T3 roundtables.

The production architecture must support autonomous agent behaviour rather than relying exclusively on a fixed sequence of LLM calls.

## 2. Agent Architecture

The platform uses four permanent core agents and dynamically selected specialist agents.

Each agent is an independent software unit with:

- A defined role and responsibilities.
- An assigned objective.
- An LLM connection through the provider-neutral integration layer.
- Structured input and output interfaces.
- Access to authorised contextual memory.
- The ability to communicate with other participating agents.
- The ability to evaluate findings and determine appropriate next actions.
- The ability to revise its conclusions based on new information.

### 2.1 Core Agents

| Agent | Role | Primary responsibility |
|---|---|---|
| Strategy Agent | Strategic analysis | Evaluates business challenges, opportunities and strategic options |
| Research Agent | Research and intelligence | Investigates industries, markets, competitors and relevant evidence |
| Critic Agent | Critical evaluation | Challenges assumptions, identifies gaps and evaluates the quality of findings |
| Synthesizer Agent | Consolidation | Produces the final structured roundtable outcome |

### 2.2 Specialist Agents

Specialist agents are selected according to the topic, industry and business requirements.

Examples:

- Marketing Agent.
- Finance Agent.
- Sales Agent.
- Operations Agent.
- Technology Agent.
- Human Resources Agent.
- Legal and Regulatory Research Agent.
- Industry-specific specialist agents.

The orchestrator determines which specialists are relevant to each session.

Specialist agents must implement the same core communication, memory, evidence and execution interfaces as permanent agents.

### 2.3 Autonomous Agent Operation

Agents must be capable of independently determining how to fulfil their assigned objectives within defined permissions.

An agent may:

- Analyse its assigned problem.
- Identify missing information.
- Request additional information or analysis.
- Initiate communication with another relevant agent.
- Challenge or question another agent's findings.
- Request additional research.
- Revise its analysis after receiving new information.
- Determine whether its task is complete.
- Report unresolved issues to the orchestrator.

Agent behaviour must be generated dynamically at runtime. Responses and decisions must not depend exclusively on hardcoded discussion scripts or a predetermined sequence of messages.

Autonomy operates within the agent's assigned role, session boundaries, permissions and execution limits.

## 3. Agent Responsibilities

### Strategy Agent

Must:

- Analyse the business problem.
- Identify opportunities and strategic alternatives.
- Evaluate potential business implications.
- Recommend strategic approaches.
- Identify assumptions and dependencies.
- Evaluate findings received from other agents.
- Request further analysis when strategic decisions depend on missing information.
- Revise strategic recommendations when new evidence changes the analysis.

### Research Agent

Must:

- Research relevant industries and markets.
- Investigate external information where required.
- Identify relevant trends and competitive factors.
- Provide source attribution for external factual claims.
- Distinguish verified information from hypotheses.
- Identify research limitations.
- Respond to research requests from other agents.
- Identify when further research is necessary.
- Update findings when new or conflicting evidence emerges.

### Critic Agent

Must:

- Review findings from other agents.
- Challenge unsupported assumptions.
- Identify logical gaps and inconsistencies.
- Evaluate the relevance and reliability of evidence.
- Identify risks and unintended consequences.
- Request further analysis where necessary.
- Communicate challenges directly to relevant agents.
- Evaluate revised findings.
- Preserve legitimate disagreements.

The Critic must not reject a recommendation merely because it differs from another agent's opinion.

### Synthesizer Agent

Must:

- Review all accepted findings.
- Consolidate relevant recommendations.
- Preserve important disagreements and uncertainty.
- Avoid introducing unsupported facts.
- Produce structured and coherent outputs.
- Maintain evidence provenance.
- Identify outstanding validation requirements.
- Incorporate relevant revisions from subsequent deliberation rounds.

The Synthesizer must not silently convert hypotheses into verified facts.

## 4. Standard Agent Input

Every agent receives a structured input object.

The input should support the following fields:

| Field | Description |
|---|---|
| roundtable_id | Unique roundtable identifier |
| session_id | Unique execution session identifier |
| topic | Main discussion topic |
| tier | T1, T2 or T3 |
| business_context | Approved business information |
| business_profile | Relevant business profile |
| industry | Applicable business sector |
| geography | Local, national or global research scope |
| assigned_task | Specific responsibility of the agent |
| previous_findings | Findings from previous agents or rounds |
| previous_evidence | Evidence items and source information |
| previous_feedback | Critic comments and unresolved issues |
| memory_context | Relevant authorised memory retrieved for the task |
| communication_history | Relevant previous agent messages |
| round_number | Current deliberation round |
| output_requirements | Expected response structure |

Fields may be optional depending on the agent and roundtable tier.

For T3, only the approved Business Brief and authorised client information may be used as business context.

Agents must receive only the information necessary and permitted for their assigned tasks.

## 5. Standard Agent Output

Every agent must return a structured response containing:

| Field | Description |
|---|---|
| agent_name | Agent identity |
| role | Assigned agent role |
| findings | Key analytical findings |
| recommendations | Proposed actions or strategic options |
| assumptions | Assumptions used |
| risks | Identified risks and limitations |
| kpis | Relevant performance indicators |
| action_plan | Proposed actions where applicable |
| executive_summary | Concise summary where applicable |
| evidence | Supporting evidence and provenance |
| next_actions | Proposed further actions |
| communication_requests | Requests to other agents where applicable |
| execution_status | Completion or failure status |

The output must be machine-readable and conform to the defined data models.

Agents must not return fabricated research references or claim that external research was conducted when it was not.

## 6. Agent Memory Architecture

Memory is a core production requirement.

The platform must provide contextual memory so agents can retain, retrieve and use relevant information throughout a roundtable session and, where authorised, across sessions.

### 6.1 Memory Types

**Agent Working Memory**

- Stores information relevant to an individual agent's current responsibilities.
- Maintains its analysis, findings, assumptions and pending tasks.
- Allows the agent to continue work without losing relevant context.

**Shared Session Memory**

- Maintains approved information shared by participating agents.
- Stores important findings, evidence, decisions and unresolved questions.
- Provides a common context for collaborative deliberation.

**Session History**

- Maintains the history of agent contributions.
- Records messages, challenges, revisions and conclusions.
- Allows agents to retrieve relevant earlier discussions.

**Persistent Knowledge Memory**

- Stores authorised information that can be reused across sessions.
- May include approved knowledge, reusable research and relevant agent experience.
- Must follow access, retention and privacy policies.

### 6.2 Memory Operations

Agents must be able to:

1. Retrieve relevant information from authorised memory.
2. Store new findings and useful information.
3. Update earlier information when conclusions change.
4. Distinguish current-session information from retained knowledge.
5. Identify the origin of retrieved information.
6. Ignore irrelevant or unauthorised memory.
7. Use previous findings to improve subsequent analysis.

Memory retrieval and updates must be available through defined interfaces rather than being dependent on manual prompt construction.

### 6.3 Memory Isolation

- T3 client information must remain isolated between clients.
- Private T3 memory must never enter public T1 or T2 contexts without explicit authorisation.
- Agent access to shared memory must follow session permissions.
- Memory access and updates must be auditable.
- Retention and deletion must follow configured policies.

## 7. Dynamic Agent-to-Agent Communication

Direct agent-to-agent communication is a core production requirement.

Agents must be able to initiate and respond to messages during deliberation without requiring every exchange to be predetermined by the orchestrator.

### 7.1 Supported Communication Types

Agents may:

- Share findings.
- Ask questions.
- Request clarification.
- Request additional research.
- Challenge assumptions.
- Identify contradictions.
- Request specialist input.
- Present counterarguments.
- Respond to criticism.
- Submit revised conclusions.
- Notify other agents that an assigned task is complete.

### 7.2 Communication Message Structure

Each message must support:

| Field | Description |
|---|---|
| message_id | Unique message identifier |
| roundtable_id | Associated roundtable |
| session_id | Associated session |
| sender_agent | Sending agent |
| recipient_agent | Receiving agent or permitted group |
| message_type | Question, finding, challenge, request, response or revision |
| message_content | Message body |
| evidence_references | Supporting evidence references |
| related_finding_id | Related finding where applicable |
| timestamp | Message creation time |
| status | Pending, delivered, processed or failed |

### 7.3 Communication Behaviour

- Agents may initiate messages when their analysis requires collaboration.
- Receiving agents must be able to interpret and respond to relevant messages.
- Messages must be available to the appropriate session participants.
- Agents must be able to incorporate relevant responses into their analysis.
- Important exchanges must be retained in the session history.
- The system must prevent unauthorised cross-session communication.
- Communication must respect execution limits and avoid uncontrolled loops.

### 7.4 Dynamic Collaboration Example

A typical exchange may follow this pattern:

1. Strategy Agent identifies a business opportunity.
2. Strategy Agent asks Research Agent to investigate market demand.
3. Research Agent supplies findings and evidence.
4. Critic Agent challenges an assumption in the market analysis.
5. Research Agent investigates the disputed point.
6. Strategy Agent revises its recommendation based on the additional findings.
7. Synthesizer incorporates the revised conclusions.

This is an illustrative workflow, not a mandatory fixed execution sequence.

## 8. Orchestration Workflow

The Agent Manager / Roundtable Orchestrator controls the session lifecycle while allowing agents to make independent decisions and communicate dynamically.

### Stage 1 — Request Validation

- Validate the roundtable request.
- Identify the service tier.
- Load approved context.
- Determine applicable geography.
- Identify output requirements.

### Stage 2 — Agent Selection

- Include the four permanent core agents.
- Identify relevant specialist agents.
- Assign responsibilities and objectives.
- Establish agent permissions.
- Configure session execution limits.
- Establish the permitted memory context.

### Stage 3 — Initial Analysis

- Agents receive their assigned tasks.
- Strategy Agent analyses the topic.
- Research Agent investigates relevant information.
- Selected specialists perform their assigned analysis.
- Agents retrieve relevant authorised memory.
- Agents return structured outputs.

### Stage 4 — Autonomous Collaboration

- Agents evaluate available findings.
- Agents initiate relevant communications.
- Agents request additional analysis where necessary.
- Agents exchange evidence and challenges.
- Agents update their working memory.
- The orchestrator maintains shared session state.

### Stage 5 — Critical Review

The Critic Agent evaluates:

- Specialist findings.
- Recommendations.
- Assumptions.
- Risks.
- Evidence items.
- Source references.
- Contradictions and missing information.

The Critic may communicate directly with relevant agents and request revisions or further investigation.

### Stage 6 — Further Deliberation

Where necessary:

- Agents respond to challenges.
- Agents revise or defend their findings.
- Additional research is requested or initiated.
- New evidence is incorporated.
- Shared session memory is updated.
- Unresolved disagreements are recorded.

This process can repeat for multiple configured rounds.

### Stage 7 — Final Synthesis

The Synthesizer receives the consolidated findings and produces the final structured outcome.

### Stage 8 — Validation and Completion

The orchestrator:

- Validates the output schema.
- Checks evidence provenance.
- Confirms required sections are present.
- Records unresolved validation requirements.
- Stores execution and communication records.
- Persists authorised memory updates.
- Marks the roundtable execution as completed or incomplete.

## 9. Multi-Round Deliberation Rules

Multi-round deliberation is a core requirement of the production platform.

Each round must preserve the history of previous contributions.

Agents may:

- Agree with previous findings.
- Challenge previous findings.
- Revise earlier conclusions.
- Introduce additional evidence.
- Identify new risks.
- Request additional analysis.
- Maintain a disagreement where evidence remains inconclusive.

The orchestrator must maintain:

- Round number.
- Agent contributions.
- Agent messages.
- Critic feedback.
- Revised findings.
- Evidence changes.
- Memory updates.
- Outstanding issues.
- Execution status.

### Termination Conditions

Deliberation may conclude when:

1. Required agents have completed their assigned tasks.
2. Material criticisms have been addressed or documented.
3. Required evidence checks have been performed.
4. The configured maximum number of rounds has been reached.
5. The orchestrator determines that further deliberation is not required under the configured completion criteria.

The system must not imply that all disagreements have been resolved merely because the execution has terminated.

## 10. Evidence and Provenance Protocol

Evidence integrity is mandatory.

Every evidence item must contain:

| Field | Description |
|---|---|
| statement | Claim or factual statement |
| status | Evidence classification |
| source | Source name or reference |
| source_url | External source URL, where applicable |
| retrieved_at | Retrieval timestamp, where applicable |
| originating_agent | Agent that introduced the evidence |

### Evidence Status Categories

**1. Verified Fact**

A claim supported by an identifiable source or explicitly supplied and approved user information.

**2. AI-Generated Hypothesis**

An analytical inference generated by an agent that has not been independently verified.

**3. Requires Validation**

A claim for which supporting information is incomplete, unavailable or insufficient.

### Evidence Rules

- Preserve source attribution between agents.
- Do not invent citations.
- Do not upgrade hypotheses to verified facts without new supporting evidence.
- Identify conflicting sources.
- Distinguish source information from agent interpretation.
- Flag outdated or inaccessible sources.
- Preserve uncertainty where evidence is incomplete.
- Record the origin of material findings.
- Maintain evidence references when findings are revised or shared between agents.

A source reference alone does not establish that a claim is correct. Evidence evaluation must consider the source and its relevance to the claim.

## 11. Disagreement and Conflict Resolution

Agents may produce conflicting findings or recommendations.

The protocol requires:

1. Record the conflicting positions.
2. Identify the underlying assumptions.
3. Compare supporting evidence.
4. Allow direct communication between relevant agents.
5. Request further research where necessary.
6. Allow agents to revise their conclusions.
7. Preserve unresolved disagreements in the final synthesis.

The Synthesizer must not arbitrarily select one position without explaining the basis for doing so.

## 12. Tier-Specific Context and Privacy Rules

### T1 — Discover

- Public sector discussion.
- General industry and business context.
- No private client business information unless authorised for public use.
- No audience interaction in the initial service model.

### T2 — Showcase

- Public sector discussion.
- Commissioned and sponsored by a registered member.
- Member's named business or project incorporated as a case study.
- Member-provided information must be handled according to the approved publication workflow.

### T3 — Decide

- Private, client-specific discussion.
- Use the approved Business Brief.
- Preserve client confidentiality.
- Do not expose private findings to other clients.
- Do not reuse T3 content in T1 or T2.
- Client participation during deliberation is available only through the separately purchased Interactive Roundtable add-on.

The orchestrator must enforce tier-specific context, memory and communication access restrictions.

## 13. Error Handling and Recovery

Every agent execution must have a recorded status.

Supported execution states should include:

- pending
- running
- completed
- failed
- retrying
- skipped

Requirements:

- Record failed executions.
- Implement configurable retry limits.
- Apply appropriate timeout controls.
- Preserve completed agent outputs.
- Prevent endless execution loops.
- Distinguish partial completion from successful completion.
- Report unavailable or incomplete results.
- Allow controlled recovery where technically possible.
- Preserve relevant communication and memory records during recovery.
- Prevent failed or incomplete agent responses from being treated as successful conclusions.

The Synthesizer must not present an incomplete session as a fully completed roundtable.

## 14. Traceability and Audit Requirements

The platform must maintain an execution record containing:

- Roundtable ID.
- Session ID.
- Agent identity.
- Agent role.
- Assigned task.
- Input context reference.
- Output reference.
- Execution timestamp.
- Deliberation round.
- Evidence references.
- Memory operations and references.
- Communication messages.
- Execution status.
- Error details, where applicable.

These records support debugging, quality evaluation, auditability and reconstruction of the deliberation process.

## 15. Output Quality Requirements

Final outputs must:

- Address the original topic.
- Reflect the approved business context.
- Separate facts from hypotheses.
- Include relevant supporting evidence.
- Identify material risks.
- Explain significant disagreements.
- Avoid unsupported certainty.
- Provide actionable recommendations where appropriate.
- Preserve traceability to agent contributions.
- Reflect material revisions made during deliberation.

For T3, additional business strategy deliverables are generated only when the client purchases the Comprehensive Business Strategy Package.

## 16. Technology and Implementation Requirements

The production implementation must support:

- Python-based backend agent components.
- Provider-neutral LLM integration.
- Structured agent interfaces and validation using Pydantic.
- An Agent Manager / Roundtable Orchestrator.
- Dynamic agent-to-agent messaging.
- Agent-specific and shared contextual memory.
- Persistent session and deliberation history.
- Appropriate database and memory storage.
- Angular frontend integration through REST APIs and JSON.
- Tailwind CSS for frontend styling.
- Authentication and session-level access control.
- Automated testing of agent behaviour and collaboration.

Technology choices for messaging infrastructure, memory retrieval and persistence may be proposed by the engineering team, subject to architectural approval.

## 17. Testing and Acceptance Requirements

The implementation must demonstrate:

1. Each core agent can execute its assigned role.
2. Specialist agents can be added through the defined interfaces.
3. Agents can independently determine appropriate next actions.
4. Agents can initiate and receive messages dynamically.
5. Agents can challenge and revise earlier findings.
6. Agents can retrieve and update authorised contextual memory.
7. Shared session context is maintained across deliberation rounds.
8. Private T3 memory remains isolated between clients.
9. Evidence provenance survives agent communication and revisions.
10. The orchestrator manages execution limits, failures and completion.
11. The Synthesizer produces a traceable final outcome.
12. Communication and execution history can be inspected for audit and debugging.

The current prototype is not required to pass production acceptance tests for capabilities that have not yet been implemented. Its actual implementation status must be documented separately.

## 18. Future Protocol Extensions

Potential extensions include:

- Advanced debate and negotiation mechanisms.
- Confidence and evidence-quality scoring.
- Human facilitator intervention.
- Client participation through an AI facilitator.
- Multilingual agent communication.
- Agent performance benchmarking.
- Continuous evaluation and improvement.
- Advanced knowledge retrieval and learning mechanisms.

These extensions must remain compatible with the core protocol, autonomous agent architecture, memory model and structured agent interfaces.