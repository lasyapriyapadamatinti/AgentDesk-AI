from typing import TypedDict


class CustomerSupportState(TypedDict):

    customer_query: str
    category: str
    retrieved_context: str
    resolution: str
    action_result: str
    final_response: str