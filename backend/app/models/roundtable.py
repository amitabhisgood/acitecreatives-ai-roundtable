
from enum import Enum
from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, Field


class RoundtableTier(str, Enum):
    T1 = "discover"
    T2 = "showcase"
    T3 = "decide"


class RoundtableStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class RoundtableRequest(BaseModel):
    topic: str = Field(min_length=5, max_length=500)
    tier: RoundtableTier
    business_name: str | None = None
    business_context: str | None = None


class RoundtableResponse(BaseModel):
    request_id: str = Field(default_factory=lambda: str(uuid4()))
    topic: str
    tier: RoundtableTier
    status: RoundtableStatus = RoundtableStatus.PENDING
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
