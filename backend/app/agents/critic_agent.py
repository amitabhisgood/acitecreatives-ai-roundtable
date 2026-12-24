import json

from backend.app.agents.base_agent import (
    BaseAgent,
    AgentInput,
    AgentOutput,
)
from backend.app.services.llm_provider import get_llm_provider


class CriticAgent(BaseAgent):

    def __init__(self):
        super().__init__(
            name="Critic Agent",
            role="Critical Analysis and Quality Review",
        )
        self.llm = get_llm_provider()

    def analyze(self, input_data: AgentInput) -> AgentOutput:

        findings_text = "\n".join(input_data.previous_findings)

        evidence_data = [
            item.model_dump(mode="json")
            for item in input_data.previous_evidence
        ]

        evidence_text = json.dumps(
            evidence_data,
            indent=2,
        )

        prompt = f"""
You are an independent critical reviewer of an AI business roundtable.

Topic: {input_data.topic}
Business context: {input_data.business_context or "Not provided"}

Specialist findings:
{findings_text}

Structured evidence received from specialists:
{evidence_text}

Critically examine the findings and their associated evidence.

Identify:
1. Unsupported claims and assumptions.
2. Missing business information.
3. Financial and operational risks.
4. Contradictions or weak recommendations.
5. Questions requiring human verification.

Evidence provenance rules:
- Preserve the original status and source when referring to existing evidence.
- Never invent, replace, or fabricate a source.
- A hypothesis must not become a verified fact without supporting evidence.
- If evidence needs further verification, classify it as requires_validation.
- New assessments must be clearly distinguished from supplied evidence.
- Use null for source when no genuine source is available.

Return ONLY valid JSON with these fields:
- executive_summary: string
- findings: array of critical observations
- recommendations: array of corrective recommendations
- assumptions: array of assumptions
- risks: array of potential risks
- kpis: array of relevant KPIs
- action_plan: array of verification actions
- evidence: array of objects containing:
  - statement: string
  - status: one of "verified_fact",
    "ai_generated_hypothesis", "requires_validation"
  - source: genuine source name or URL, otherwise null

Evidence rules:
- verified_fact: explicitly supported by supplied context or genuine sources.
- ai_generated_hypothesis: reasoned assessment.
- requires_validation: needs external or human verification.
- Do not classify unsupported claims as verified facts.

Do not invent facts, statistics, or citations.
"""

        response = self.llm.generate(prompt)
        data = json.loads(response)

        return AgentOutput(
            agent_name=self.name,
            role=self.role,
            executive_summary=data.get("executive_summary"),
            findings=data.get("findings", []),
            recommendations=data.get("recommendations", []),
            assumptions=data.get("assumptions", []),
            risks=data.get("risks", []),
            kpis=data.get("kpis", []),
            action_plan=data.get("action_plan", []),
            evidence=data.get("evidence", []),
        )