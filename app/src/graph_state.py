from typing import TypedDict, Optional

from src.email_schema import EmailIntelligence

class EmailState(TypedDict):
    email: str
    analysis: Optional[EmailIntelligence]
    route: str
    error: Optional[str]