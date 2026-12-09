from langchain_core.prompts import ChatPromptTemplate

from src.classifier import llm
from src.intent_schema import EmailIntent


prompt = ChatPromptTemplate.from_template("""
    You are an email intent detection system.

    Identify the primary intent of the email.

    Possible intents:
    - request
    - inquiry
    - invitation
    - complaint
    - confirmation
    - notification
    - offer
    - follow_up
    - other

    Determine whether the recipient needs to take action.

    If an action is required, describe it clearly.
    If no action is required, use "None".

    Email:
    {email}
""")


structured_llm = llm.with_structured_output(
    EmailIntent,
    method="json_schema"
)

chain = prompt | structured_llm


def detect_intent(email):

    return chain.invoke({
        "email": email
    })