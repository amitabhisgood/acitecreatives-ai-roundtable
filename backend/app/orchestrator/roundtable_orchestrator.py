from backend.app.agents.base_agent import AgentInput
from backend.app.agents.strategy_agent import StrategyAgent
from backend.app.agents.research_agent import ResearchAgent
from backend.app.agents.critic_agent import CriticAgent
from backend.app.agents.synthesizer_agent import SynthesizerAgent
from backend.app.services.evidence_validator import validate_evidence


class RoundtableOrchestrator:

    def __init__(self):
        self.agents = [
            StrategyAgent(),
            ResearchAgent(),
        ]
        self.critic = CriticAgent()
        self.synthesizer = SynthesizerAgent()

    def run_roundtable(
        self,
        topic: str,
        business_context: str | None = None,
    ) -> dict:

        agent_input = AgentInput(
            topic=topic,
            business_context=business_context,
        )

        # Stage 1: Specialist analysis
        specialist_results = []

        for agent in self.agents:
            result = agent.analyze(agent_input)

            result = result.model_copy(
                update={
                    "evidence": validate_evidence(
                        result.evidence,
                        business_context,
                    )
                }
            )

            specialist_results.append(result)

        specialist_findings = [
            finding
            for result in specialist_results
            for finding in result.findings
        ]

        specialist_evidence = [
            evidence
            for result in specialist_results
            for evidence in result.evidence
        ]

        # Stage 2: Critical review
        critic_input = AgentInput(
            topic=topic,
            business_context=business_context,
            previous_findings=specialist_findings,
            previous_evidence=specialist_evidence,
        )

        critic_result = self.critic.analyze(critic_input)

        critic_result = critic_result.model_copy(
            update={
                "evidence": validate_evidence(
                    critic_result.evidence,
                    business_context,
                )
            }
        )

        # Stage 3: Consolidation
        all_findings = (
            specialist_findings
            + critic_result.findings
        )

        all_evidence = (
            specialist_evidence
            + critic_result.evidence
        )

        synthesis_input = AgentInput(
            topic=topic,
            business_context=business_context,
            previous_findings=all_findings,
            previous_evidence=all_evidence,
        )

        synthesis_result = self.synthesizer.analyze(
            synthesis_input
        )

        synthesis_result = synthesis_result.model_copy(
            update={
                "evidence": validate_evidence(
                    synthesis_result.evidence,
                    business_context,
                )
            }
        )

        return {
            "specialist_outputs": specialist_results,
            "critic_output": critic_result,
            "synthesis_output": synthesis_result,
        }