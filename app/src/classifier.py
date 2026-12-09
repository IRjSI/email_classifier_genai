import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from src.schemas import EmailClassification


load_dotenv()

MODEL_NAME = "openai/gpt-oss-120b"

llm = ChatGroq(
    model=MODEL_NAME,
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
            You are an intelligent email classification system.

            Classify emails into:
            work, personal, finance, marketing,
            notifications, opportunities.

            Assign priority:
            low, medium, high, urgent.

            Use the examples to understand the
            classification conventions.
        """
    ),
    (
        "human",
        """
            Email:
            Subject: Your payment was successful
            Body: We received your payment of Rs. 2000.
        """
    ),
    (
        "ai",
        """
            Category: finance
            Priority: low
            Explanation: Payment confirmation.
        """
    ),
    (
        "human",
        """
            Email:
            Subject: Technical Interview
            Body: We would like to invite you for an
            interview next Monday.
        """
    ),
    (
        "ai",
        """
            Category: opportunities
            Priority: high
            Explanation: Interview invitation requiring
            a timely response.    
        """
    ),
    (
        "human",
        """
            Email:
            Subject: Weekly Newsletter
            Body: Here are this week's latest articles.
        """
    ),
    (
        "ai",
        """
            Category: marketing
            Priority: low
            Explanation: Routine newsletter.
        """
    ),
    (
        "human",
        """
            Classify this email:\n{email}
            Also provide a confidence score between 0 and 1
            representing your confidence in the classification.

            Use lower values when the email is ambiguous
            or insufficient information is available.
        """
    )
])

structured_llm = llm.with_structured_output(
    EmailClassification,
    method="json_schema"
)


chain = prompt | structured_llm


def classify_email(email):

    response = chain.invoke({
        "email": email
    })

    return response