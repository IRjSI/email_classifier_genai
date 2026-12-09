from langchain_core.runnables import RunnableParallel, RunnableLambda

from src.classifier import chain as classification_chain
from src.intent_detector import chain as intent_chain
from src.extractor import chain as extraction_chain

from src.email_schema import EmailIntelligence


parallel_chain = RunnableParallel(
    classification=classification_chain.with_retry(
        stop_after_attempt=3
    ),
    intent=intent_chain.with_retry(
        stop_after_attempt=3
    ),
    extracted_information=extraction_chain.with_retry(
        stop_after_attempt=3
    )
)

email_intelligence_chain = (
    parallel_chain
    | RunnableLambda(
        lambda result: EmailIntelligence(**result)
    )
)


def analyze_email(email):

    return email_intelligence_chain.invoke({
        "email": email
    })