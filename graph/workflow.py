from langgraph.graph import StateGraph, START, END

from graph.state import CustomerSupportState
from graph.nodes import (
    classifier_node,
    retrieval_node,
    resolution_node,
    action_node,
    response_node
)


def build_workflow():

    workflow = StateGraph(CustomerSupportState)

    # Add nodes
    workflow.add_node("classifier", classifier_node)
    workflow.add_node("retrieval", retrieval_node)
    workflow.add_node("resolution", resolution_node)
    workflow.add_node("action", action_node)
    workflow.add_node("response", response_node)

    # Connect nodes
    workflow.add_edge(START, "classifier")
    workflow.add_edge(START, "retrieval")

    workflow.add_edge("classifier", "resolution")
    workflow.add_edge("retrieval", "resolution")

    workflow.add_edge("resolution", "action")
    workflow.add_edge("action", "response")
    workflow.add_edge("response", END)

    return workflow.compile()