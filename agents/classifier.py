import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def classify_query(customer_message):

    prompt = f"""
    You are a customer support classification agent.

    Classify the customer's message into exactly one of these categories:
    - Order Status
    - Refund
    - Payment Issue
    - Technical Issue
    - Account Issue
    - General Query

    Return only the category name.

    Customer Message: {customer_message}
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text.strip()