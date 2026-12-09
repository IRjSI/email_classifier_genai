from langchain_core.prompts import ChatPromptTemplate

from src.classifier import llm
from src.extraction_schema import ExtractedInformation


prompt = ChatPromptTemplate.from_template("""
    You are an information extraction system.

    Extract information from the provided email.

    Return ONLY a JSON object containing these exact fields:

    {{
        "dates": [],
        "times": [],
        "organizations": [],
        "people": [],
        "deadlines": [],
        "amounts": [],
        "important_details": []
    }}

    Rules:
    1. Every field must be present.
    2. Every field must contain an array of strings.
    3. Use empty arrays when information is unavailable.
    4. Extract only information explicitly present.
    5. Do not invent information.
    6. Preserve context associated with dates and deadlines.
    7. Do NOT return a JSON schema or field definitions.
    Return extracted email information only.

    Email:
    {email}
""")


structured_llm = llm.with_structured_output(
    ExtractedInformation,
    method="json_schema"
)


chain = prompt | structured_llm


def extract_information(email):

    return chain.invoke({
        "email": email
    })