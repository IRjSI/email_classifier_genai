from pydantic import BaseModel, Field
from typing import Literal

class EmailClassification(BaseModel):

    category: Literal[
        "work",
        "personal",
        "finance",
        "marketing",
        "notifications",
        "opportunities"
    ]

    priority: Literal[
        "low",
        "medium",
        "high",
        "urgent"
    ]

    explanation: str = Field(description="Reason behind the classification and priority")