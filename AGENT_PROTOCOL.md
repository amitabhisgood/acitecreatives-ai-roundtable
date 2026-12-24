# AciteCreatives AI Roundtable — Agent Communication and Orchestration Protocol

## 1. Purpose

This document defines the communication, execution, collaboration and evidence-handling standards for AI agents operating within the AciteCreatives AI Roundtable platform.

The protocol ensures that agents work within clearly defined responsibilities, share structured information, challenge assumptions and produce traceable outcomes.

It applies to T1, T2 and T3 roundtables.

---

## 2. Agent Architecture

The platform uses four permanent core agents and dynamically selected specialist agents.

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

---

## 3. Agent Responsibilities

### Strategy Agent

Must:

- Analyse the business problem.
- Identify opportunities and strategic alternatives.
- Evaluate potential business implications.
- Recommend strategic approaches.
- Identify assumptions and dependencies.

### Research Agent

Must:

- Research relevant industries and markets.
- Investigate external information where required.
- Identify relevant trends and competitive factors.
- Provide source attribution for external factual claims.
- Distinguish verified information from hypotheses.
- Identify research limitations.

### Critic Agent

Must:

- Review findings from other agents.
- Challenge unsupported assumptions.
- Identify logical gaps and inconsistencies.
- Evaluate the relevance and reliability of evidence.
- Identify risks and unintended consequences.
- Request further analysis where necessary.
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

The Synthesizer must not silently convert hypotheses into verified facts.

---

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
| round_number | Current deliberation round |
| output_requirements | Expected response structure |

Fields may be optional depending on the agent and roundtable tier.

For T3, only the approved Business Brief and authorised client information may be used as business context.

---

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
| execution_status | Completion or failure status |

The output must be machine-readable and conform to the defined data models.

Agents must not return fabricated research references or claim that external research was conducted when it was not.

---

## 6. Orchestration Workflow

The orchestrator controls the complete execution lifecycle.

### Stage 1 — Request Validation

- Validate the roundtable request.
- Identify the service tier.
- Load approved context.
- Determine applicable geography.
- Identify output requirements.

### Stage 2 — Agent Selection

- Include the four permanent core agents.
- Identify relevant specialist agents.
- Assign responsibilities.
- Avoid unnecessary duplication of agent roles.

### Stage 3 — Initial Specialist Analysis

- Strategy Agent analyses the topic.
- Research Agent investigates relevant information.
- Selected specialists perform their assigned analysis.
- All agents return structured outputs.

### Stage 4 — Critical Review

The Critic Agent receives:

- Specialist findings.
- Recommendations.
- Assumptions.
- Risks.
- Evidence items.
- Source references.

It identifies gaps, contradictions and areas requiring further investigation.

### Stage 5 — Further Deliberation

Where necessary:

- The orchestrator assigns additional tasks.
- Relevant agents review the Critic's feedback.
- Agents revise or defend their findings.
- New evidence is incorporated.
- Unresolved disagreements are recorded.

This process can repeat for multiple configured rounds.

### Stage 6 — Final Synthesis

The Synthesizer receives the consolidated findings and produces the final structured outcome.

### Stage 7 — Validation and Completion

The orchestrator:

- Validates the output schema.
- Checks evidence provenance.
- Confirms required sections are present.
- Records unresolved validation requirements.
- Stores execution records.
- Marks the roundtable execution as completed or incomplete.

---

## 7. Multi-Round Deliberation Rules

Multi-round deliberation is a core requirement of the production platform.

Each round must preserve the history of previous contributions.

Agents may:

- Agree with previous findings.
- Challenge previous findings.
- Revise earlier conclusions.
- Introduce additional evidence.
- Identify new risks.
- Maintain a disagreement where evidence remains inconclusive.

The orchestrator must maintain:

- Round number.
- Agent contributions.
- Critic feedback.
- Revised findings.
- Evidence changes.
- Outstanding issues.
- Execution status.

### Termination Conditions

Deliberation may conclude when:

1. Required agents have completed their assigned tasks.
2. Material criticisms have been addressed or documented.
3. Required evidence checks have been performed.
4. The configured maximum number of rounds has been reached.

The system must not imply that all disagreements have been resolved merely because the execution has terminated.

---

## 8. Evidence and Provenance Protocol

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

A source reference alone does not establish that a claim is correct. Evidence evaluation must consider the source and its relevance to the claim.

---

## 9. Disagreement and Conflict Resolution

Agents may produce conflicting findings or recommendations.

The protocol requires:

1. Record the conflicting positions.
2. Identify the underlying assumptions.
3. Compare supporting evidence.
4. Request further research where necessary.
5. Allow agents to revise their conclusions.
6. Preserve unresolved disagreements in the final synthesis.

The Synthesizer must not arbitrarily select one position without explaining the basis for doing so.

---

## 10. Tier-Specific Context and Privacy Rules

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

The orchestrator must enforce tier-specific context and access restrictions.

---

## 11. Error Handling and Recovery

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

The Synthesizer must not present an incomplete session as a fully completed roundtable.

---

## 12. Traceability and Audit Requirements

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
- Execution status.
- Error details, where applicable.

These records support debugging, quality evaluation and auditability.

---

## 13. Output Quality Requirements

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

For T3, additional business strategy deliverables are generated only when the client purchases the Comprehensive Business Strategy Package.

---

## 14. Future Protocol Extensions

Potential extensions include:

- Agent-to-agent messaging.
- Dynamic agent discovery.
- Advanced debate and negotiation mechanisms.
- Confidence and evidence-quality scoring.
- Human facilitator intervention.
- Client participation through an AI facilitator.
- Multilingual agent communication.
- Agent performance benchmarking.
- Continuous evaluation and improvement.

These extensions must remain compatible with the core protocol and structured agent interfaces.