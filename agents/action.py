from tools.ticket_tool import create_ticket


def perform_action(customer_query, category, resolution):

    if category in ["Payment Issue", "Technical Issue", "Account Issue"]:

        result = create_ticket(
            customer_query,
            category,
            resolution
        )

        return result

    return "No action required."