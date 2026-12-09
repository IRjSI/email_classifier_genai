from langchain_core.prompts import ChatPromptTemplate

from src.classifier import llm
from src.extraction_schema import ExtractedInformation


prompt = ChatPromptTemplate.from_template("""
    You are an information extraction system.

    Extract relevant information from the email.

    Extract:
    - Dates and their associated events
    - Times and their associated events
    - Organizations
    - People
    - Deadlines and what they apply to
    - Monetary amounts
    - Other important details

    Rules:
    1. Extract only information explicitly present.
    2. Do not invent missing information.
    3. Preserve the context associated with dates and deadlines.
    4. Return empty lists when information is absent.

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