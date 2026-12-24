import json

from backend.app.agents.base_agent import (
    BaseAgent,
    AgentInput,
    AgentOutput,
)
from backend.app.services.llm_provider import get_llm_provider


class SynthesizerAgent(BaseAgent):

    def __init__(self):
        super().__init__(
            name="Synthesizer Agent",
            role="Business Intelligence Synthesis",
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
You are the lead business intelligence synthesizer
for an AI roundtable serving Indian MSMEs.

Topic: {input_data.topic}
Business context: {input_data.business_context or "Not provided"}

Inputs from specialist agents and the critic:
{findings_text}

Structured evidence received from previous agents:
{evidence_text}

Prepare a consolidated business assessment.

Evidence provenance rules:
- Preserve the original status and source of supplied evidence.
- Never invent, replace, or fabricate a source.
- Do not upgrade a hypothesis or unverified claim to verified_fact.
- Keep unsupported claims classified as requires_validation.
- Distinguish new AI-generated assessments from supplied evidence.
- Use null for source when no genuine source is available.
- Preserve uncertainty and contradictions from earlier agents.

Return ONLY valid JSON with these fields:
- executive_summary: string
- findings: array of key business findings
- recommendations: array of priority recommendations
- assumptions: array of assumptions
- risks: array of business risks
- kpis: array of measurable success metrics
- action_plan: array of practical actions for the next 30 days
- evidence: array of objects containing:
  - statement: string
  - status: one of "verified_fact",
    "ai_generated_hypothesis", "requires_validation"
  - source: genuine source name or URL, otherwise null

Evidence rules:
- verified_fact: explicitly supported by supplied context or genuine sources.
- ai_generated_hypothesis: reasoned analysis, not independently verified.
- requires_validation: needs external data or human confirmation.
- Never classify unsupported claims as verified facts.

Do not invent statistics or claim external research.
Use clear, practical language.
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