import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

MODEL_NAME = "openai/gpt-oss-120b"

llm = ChatGroq(
    model=MODEL_NAME,
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
    You are an intelligent email classification system.

    Classify the email into one category:
    work, personal, finance, marketing,
    notifications, opportunities.

    Assign one priority:
    low, medium, high, urgent.

    Email:
    {email}

    Return the category and priority with a brief explanation.
""")

chain = prompt | llm

def classify_email(email):

    response = chain.invoke({
        "email": email
    })

    return response.content