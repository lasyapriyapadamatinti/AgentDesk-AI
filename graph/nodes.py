import time
from agents.classifier import classify_query
from agents.retrieval import retrieve_information
from graph.state import CustomerSupportState
from agents.resolution import resolve_query
from agents.action import perform_action
from agents.response import generate_response


def classifier_node(state: CustomerSupportState):
    print("Classifier started")
    start = time.time()
    category = classify_query(state["customer_query"])
    end = time.time()
    print(f"Classifier Time: {end - start:.2f} seconds")
    return {
        "category": category
    }

def retrieval_node(state: CustomerSupportState):
    print("Retrieval started")
    start = time.time()
    context = retrieve_information(state["customer_query"])
    end = time.time()
    print(f"Retrieval Time: {end - start:.2f} seconds")
    return {
        "retrieved_context": context
    }

def resolution_node(state: CustomerSupportState):
    start = time.time()
    resolution = resolve_query(
        state["customer_query"],
        state["retrieved_context"]
    )
    end = time.time()
    print(f"Resolution Time: {end - start:.2f} seconds")
    return {
        "resolution": resolution
    }

def action_node(state: CustomerSupportState):
    start = time.time()
    action_result = perform_action(
        state["customer_query"],
        state["category"],
        state["resolution"]
    )
    end = time.time()
    print(f"Action Time: {end - start:.2f} seconds")
    return {
        "action_result": action_result
    }

def response_node(state: CustomerSupportState):
    start = time.time()
    final_response = generate_response(
        state["customer_query"],
        state["resolution"],
        state["action_result"]
    )
    end = time.time()
    print(f"Response Time: {end - start:.2f} seconds")
    return {
        "final_response": final_response
    }