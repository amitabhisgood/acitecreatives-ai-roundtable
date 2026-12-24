
import json

from backend.app.agents.base_agent import (
    BaseAgent,
    AgentInput,
    AgentOutput,
)
from backend.app.services.llm_provider import get_llm_provider


class StrategyAgent(BaseAgent):

    def __init__(self):
        super().__init__(
            name="Strategy Agent",
            role="Business Strategy and Growth Analysis",
        )
        self.llm = get_llm_provider()

    def analyze(self, input_data: AgentInput) -> AgentOutput:

        prompt = f"""
You are a business strategy specialist advising Indian MSMEs.

Topic: {input_data.topic}
Business context: {input_data.business_context or "Not provided"}

Return ONLY valid JSON with these fields:
- executive_summary: string
- findings: array of three key business findings
- recommendations: array of three practical recommendations
- assumptions: array of assumptions
- risks: array of potential business risks
- kpis: array of measurable KPIs
- action_plan: array of practical actions
- evidence: array of objects containing:
  - statement: string
  - status: one of "verified_fact",
    "ai_generated_hypothesis", "requires_validation"
  - source: source name or URL, otherwise null

Evidence rules:
- verified_fact: explicitly supported by supplied context or sources.
- ai_generated_hypothesis: your reasoned suggestion or inference.
- requires_validation: needs external data or human confirmation.
- Never classify an unsupported claim as verified_fact.

Use concise, actionable language.
Do not invent facts or statistics.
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
