def generate_response(customer_query, resolution, action_result):

    if action_result == "No action required.":
        return resolution

    failed = ("Ticket creation", "Unable to", "Action could not")

    if not action_result or action_result.startswith(failed):
        return (
            f"{resolution}\n\nWe couldn't create a support ticket. "
            "Please contact our support team."
        )

    return f"{resolution}\n\n**Support ticket:** {action_result}"