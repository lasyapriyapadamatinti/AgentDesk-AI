from tools.ticket_tool import create_ticket


ACTION_REQUIRED_CATEGORIES = {
    "Payment Issue",
    "Technical Issue",
    "Account Issue"
}


def perform_action(customer_query, category, resolution):

    if not customer_query or not customer_query.strip():
        return "Action could not be performed: Customer query is missing."

    if category not in ACTION_REQUIRED_CATEGORIES:
        return "No action required."

    if not resolution or not resolution.strip():
        return "Ticket creation skipped: Resolution information is missing."

    try:

        result = create_ticket(
            customer_query,
            category,
            resolution
        )

        if not result:
            return "Ticket creation failed. Human assistance is required."

        return str(result)

    except Exception as e:

        print(f"Action Agent Error: {e}")

        return (
            "Unable to complete the requested action due to a system error. "
            "Human assistance is required."
        )