import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def resolve_query(customer_query, retrieved_context):

    prompt = f"""
    You are a customer support resolution agent.

    Your job is to determine an appropriate solution
    based on the company's policies.

    Company Policies:
    {retrieved_context}

    Customer Query:
    {customer_query}

    Instructions:
    - Analyse the customer's problem.
    - Use the provided company policies.
    - Suggest an appropriate solution.
    - Do not invent company policies.
    - If information is insufficient, say that human assistance is required.
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text.strip()