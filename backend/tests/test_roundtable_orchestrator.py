from unittest.mock import patch

from backend.app.orchestrator.roundtable_orchestrator import (
    RoundtableOrchestrator,
)
from backend.app.agents.critic_agent import CriticAgent
from backend.app.agents.synthesizer_agent import SynthesizerAgent
from backend.app.agents.strategy_agent import StrategyAgent
from backend.app.agents.base_agent import EvidenceItem, EvidenceStatus
from backend.app.services.evidence_validator import validate_evidence


def test_roundtable_executes_all_agents():

    orchestrator = RoundtableOrchestrator()

    results = orchestrator.run_roundtable(
        topic="How can a dental clinic increase patient appointments?",
        business_context="A small dental clinic in Bengaluru",
    )

    assert len(results["specialist_outputs"]) == 2
    assert results["critic_output"].agent_name == "Critic Agent"
    assert results["synthesis_output"].agent_name == "Synthesizer Agent"


def test_synthesizer_receives_all_findings():

    orchestrator = RoundtableOrchestrator()

    results = orchestrator.run_roundtable(
        topic="How can a dental clinic increase patient appointments?"
    )

    synthesis = results["synthesis_output"]

    assert len(synthesis.findings) == 1
    assert len(synthesis.recommendations) == 1
    assert "Mock AI response" in synthesis.findings[0]


def test_agents_return_classified_evidence():

    orchestrator = RoundtableOrchestrator()

    results = orchestrator.run_roundtable(
        topic="How can a dental clinic increase patient appointments?",
        business_context="A small dental clinic in Bengaluru",
    )

    for agent_output in results["specialist_outputs"]:
        assert len(agent_output.evidence) >= 1

        for evidence in agent_output.evidence:
            assert evidence.status.value in [
                "verified_fact",
                "ai_generated_hypothesis",
                "requires_validation",
            ]

    assert len(results["critic_output"].evidence) >= 1
    assert len(results["synthesis_output"].evidence) >= 1


def test_orchestrator_passes_evidence_between_stages():

    original_analyze = CriticAgent.analyze
    captured_inputs = []

    def critic_spy(self, input_data):
        captured_inputs.append(input_data)
        return original_analyze(self, input_data)

    with patch.object(CriticAgent, "analyze", critic_spy):

        orchestrator = RoundtableOrchestrator()

        orchestrator.run_roundtable(
            topic="How can a dental clinic increase patient appointments?",
            business_context="A small dental clinic in Bengaluru",
        )

    assert len(captured_inputs) == 1

    critic_input = captured_inputs[0]

    assert len(critic_input.previous_evidence) > 0

    assert all(
        item.statement and item.status
        for item in critic_input.previous_evidence
    )


def test_evidence_provenance_is_preserved_between_stages():

    captured_critic_inputs = []
    captured_synthesizer_inputs = []

    original_critic = CriticAgent.analyze
    original_synthesizer = SynthesizerAgent.analyze

    def critic_spy(self, input_data):
        captured_critic_inputs.append(input_data)
        return original_critic(self, input_data)

    def synthesizer_spy(self, input_data):
        captured_synthesizer_inputs.append(input_data)
        return original_synthesizer(self, input_data)

    with patch.object(CriticAgent, "analyze", critic_spy), \
         patch.object(SynthesizerAgent, "analyze", synthesizer_spy):

        orchestrator = RoundtableOrchestrator()

        results = orchestrator.run_roundtable(
            topic="Dental clinic appointment growth",
            business_context="A small dental clinic in Bengaluru",
        )

    critic_evidence = captured_critic_inputs[0].previous_evidence

    expected_critic_evidence = [
        item
        for output in results["specialist_outputs"]
        for item in output.evidence
    ]

    assert critic_evidence == expected_critic_evidence

    synthesis_evidence = (
        results["specialist_outputs"][0].evidence
        + results["specialist_outputs"][1].evidence
        + results["critic_output"].evidence
    )

    assert (
        captured_synthesizer_inputs[0].previous_evidence
        == synthesis_evidence
    )


def test_unsupported_verified_claim_is_downgraded():

    evidence = [
        EvidenceItem(
            statement="Bengaluru patients prefer online booking.",
            status=EvidenceStatus.VERIFIED,
            source="General demographic profile of Bengaluru",
        )
    ]

    result = validate_evidence(evidence)

    assert result[0].status == EvidenceStatus.VALIDATION_REQUIRED
    assert result[0].source is None


def test_hypothesis_remains_hypothesis():

    evidence = [
        EvidenceItem(
            statement="WhatsApp booking may improve conversions.",
            status=EvidenceStatus.HYPOTHESIS,
        )
    ]

    result = validate_evidence(evidence)

    assert result[0].status == EvidenceStatus.HYPOTHESIS


def test_user_context_supported_claim_remains_verified():

    context = "The clinic is located in Bengaluru."

    evidence = [
        EvidenceItem(
            statement="The clinic is located in Bengaluru.",
            status=EvidenceStatus.VERIFIED,
            source="User-provided business context",
        )
    ]

    result = validate_evidence(evidence, context)

    assert result[0].status == EvidenceStatus.VERIFIED


def test_orchestrator_validates_specialist_evidence():

    original_analyze = StrategyAgent.analyze

    def strategy_spy(self, input_data):
        result = original_analyze(self, input_data)

        return result.model_copy(
            update={
                "evidence": [
                    EvidenceItem(
                        statement="Bengaluru patients prefer online booking.",
                        status=EvidenceStatus.VERIFIED,
                        source="General demographic profile",
                    )
                ]
            }
        )

    with patch.object(StrategyAgent, "analyze", strategy_spy):

        orchestrator = RoundtableOrchestrator()

        results = orchestrator.run_roundtable(
            topic="Dental clinic appointment growth"
        )

    evidence = results["specialist_outputs"][0].evidence[0]

    assert evidence.status == EvidenceStatus.VALIDATION_REQUIRED
    assert evidence.source is None