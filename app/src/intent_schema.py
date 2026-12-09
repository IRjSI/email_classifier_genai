from pydantic import BaseModel, Field
from typing import Literal

class EmailIntent(BaseModel):

    intent: Literal[
        "request",
        "inquiry",
        "invitation",
        "complaint",
        "confirmation",
        "notification",
        "offer",
        "follow_up",
        "other"
    ]

    action_required: bool = Field(description="does this task require action")

    requested_action: str = Field(
        description="What the sender wants the recipient to do"
    )

    explanation: str