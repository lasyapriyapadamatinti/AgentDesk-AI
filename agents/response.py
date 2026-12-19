import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_response(customer_query, resolution, action_result):

    prompt = f"""
    You are a professional customer support response agent.

    Customer Query:
    {customer_query}

    Suggested Resolution:
    {resolution}

    Action Result:
    {action_result}

    Instructions:
    - Write a friendly and professional response.
    - Explain the solution clearly.
    - Include the ticket ID if a ticket was created.
    - Do not claim an action was completed unless the action result confirms it.
    - Keep the response concise.
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text.strip()