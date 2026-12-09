from pydantic import BaseModel

from src.schemas import EmailClassification
from src.intent_schema import EmailIntent
from src.extraction_schema import ExtractedInformation

class EmailIntelligence(BaseModel):

    classification: EmailClassification
    intent: EmailIntent
    extracted_information: ExtractedInformation