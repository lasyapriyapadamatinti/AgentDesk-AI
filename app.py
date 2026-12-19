from graph.workflow import build_workflow

# Build the workflow
app = build_workflow()

# Customer query
initial_state = {
    "customer_query": "My payment was deducted but my order was not confirmed."
}

# Execute the workflow
result = app.invoke(initial_state)

# Display final response
print("\n========== AGENTDESK AI ==========")
print("\nCustomer Query:")
print(result["customer_query"])

print("\nCategory:")
print(result["category"])

print("\nAction Result:")
print(result["action_result"])

print("\nFinal Response:")
print(result["final_response"])