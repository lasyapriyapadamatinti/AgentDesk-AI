from llm import generate
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
            attempts=2,
            initial_delay=1,
            max_delay=2
        )
    )
)

CATEGORIES = [
    "Order Status",
    "Refund",
    "Payment Issue",
    "Technical Issue",
    "Account Issue",
    "General Query"
]


def classify_query(customer_message):

    if not customer_message or not customer_message.strip():
        return "General Query"

    prompt = f"""
    ROLE:
    You are an intelligent customer support classification agent.

    TASK:
    Analyse the customer's message and classify it into
    exactly ONE of the following categories:

    1. Order Status:
       Questions about order tracking, delivery, shipping
       or delayed orders.

    2. Refund:
       Questions about refunds, returns, cancellations
       or reimbursement.

    3. Payment Issue:
       Failed transactions, incorrect charges, payment
       processing or billing problems.

    4. Technical Issue:
       Website errors, application bugs, technical
       failures or product-related technical problems.

    5. Account Issue:
       Login problems, password resets, account access
       or account-related settings.

    6. General Query:
       General questions, product enquiries or messages
       that do not fit the other categories.

    CLASSIFICATION RULES:

    - Understand the customer's primary concern.
    - Choose the category that best represents the issue.
    - Do not classify based on individual keywords alone.
    - If multiple issues are mentioned, prioritise the
      customer's main concern.
    - If the message is unclear or does not fit the
      available categories, choose General Query.
    - Do not explain your classification.

    CUSTOMER MESSAGE:
    <message>
    {customer_message}
    </message>

    OUTPUT:
    Return only one category name from the provided list.
    """

    category = generate(prompt)

    if category not in CATEGORIES:
        return "General Query"

    return category