from abc import ABC, abstractmethod
from enum import Enum

from pydantic import BaseModel, Field


class EvidenceStatus(str, Enum):
    VERIFIED = "verified_fact"
    HYPOTHESIS = "ai_generated_hypothesis"
    VALIDATION_REQUIRED = "requires_validation"


class EvidenceItem(BaseModel):
    statement: str
    status: EvidenceStatus
    source: str | None = None


class AgentInput(BaseModel):
    topic: str
    business_context: str | None = None
    previous_findings: list[str] = Field(default_factory=list)
    previous_evidence: list[EvidenceItem] = Field(default_factory=list)


class AgentOutput(BaseModel):
    agent_name: str
    role: str
    findings: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list)
    risks: list[str] = Field(default_factory=list)
    kpis: list[str] = Field(default_factory=list)
    action_plan: list[str] = Field(default_factory=list)
    executive_summary: str | None = None
    evidence: list[EvidenceItem] = Field(default_factory=list)


class BaseAgent(ABC):

    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role

    @abstractmethod
    def analyze(self, input_data: AgentInput) -> AgentOutput:
        pass