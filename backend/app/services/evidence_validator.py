from backend.app.agents.base_agent import (
    EvidenceItem,
    EvidenceStatus,
)


def validate_evidence(
    evidence: list[EvidenceItem],
    business_context: str | None = None,
) -> list[EvidenceItem]:

    validated = []

    for item in evidence:

        if item.status != EvidenceStatus.VERIFIED:
            validated.append(item)
            continue

        source = (item.source or "").strip()

        # Only accept explicit user-provided context as a
        # verified source when the claim directly matches it.
        if (
            source == "User-provided business context"
            and business_context
            and item.statement.lower() in business_context.lower()
        ):
            validated.append(item)
            continue

        # Unsupported verified claims require validation.
        validated.append(
            item.model_copy(
                update={
                    "status": EvidenceStatus.VALIDATION_REQUIRED,
                    "source": None,
                }
            )
        )

    return validated