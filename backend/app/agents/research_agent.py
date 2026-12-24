
import json

from backend.app.agents.base_agent import (
    BaseAgent,
    AgentInput,
    AgentOutput,
)
from backend.app.services.llm_provider import get_llm_provider


class ResearchAgent(BaseAgent):

    def __init__(self):
        super().__init__(
            name="Research Agent",
            role="Market and Industry Research",
        )
        self.llm = get_llm_provider()

    def analyze(self, input_data: AgentInput) -> AgentOutput:

        prompt = f"""
You are a market research specialist advising Indian MSMEs.

Topic: {input_data.topic}
Business context: {input_data.business_context or "Not provided"}

Analyse:
1. Market opportunities.
2. Customer behaviour.
3. Competitor considerations.
4. Industry trends.

Return ONLY valid JSON with these fields:
- executive_summary: string
- findings: array of key research findings
- recommendations: array of practical recommendations
- assumptions: array of assumptions
- risks: array of potential market risks
- kpis: array of measurable KPIs
- action_plan: array of suggested research actions
- evidence: array of objects containing:
  - statement: string
  - status: one of "verified_fact",
    "ai_generated_hypothesis", "requires_validation"
  - source: source name or URL, otherwise null

Evidence rules:
- verified_fact: explicitly supported by supplied context or sources.
- ai_generated_hypothesis: reasoned analysis, not independently verified.
- requires_validation: needs external data or human confirmation.
- Never claim live research or invent sources.

Use concise language.
Do not invent statistics.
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
