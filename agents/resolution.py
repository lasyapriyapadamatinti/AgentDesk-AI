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


def resolve_query(customer_query, retrieved_context):

    fallback = (
        "We need a support team member to look into this. "
        "Please contact our support team."
    )

    if not retrieved_context or not retrieved_context.strip():
        return fallback

    prompt = f"""
You are a customer support representative replying directly to a customer.

COMPANY POLICIES:
{retrieved_context}

CUSTOMER MESSAGE:
{customer_query}

Rules:
- Address the customer as "you". Never write "the customer".
- Use only the policies above. Do not invent anything.
- If details are missing (such as an Order ID), ask for them.
- If the policies don't cover the issue, say a support team member is needed.
- Never claim an action or lookup has been done. Do not mention tickets.
- No headings, policy numbers or internal explanations.
- Keep it under 80 words.
"""

    return generate(prompt) or fallback