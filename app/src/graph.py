from langgraph.graph import StateGraph, START

from src.graph_state import EmailState
from src.nodes import (
    analyze_node,
    route_node,
    manual_review_handler,
    urgent_handler,
    opportunity_handler,
    action_handler,
    general_handler,
    fallback_handler
)


builder = StateGraph(EmailState)


def decide_after_analysis(state):

    if state.get("error"):
        return "fallback"

    return "route"


builder.add_node("analyze", analyze_node)
builder.add_node("route", route_node)
builder.add_node("manual_review", manual_review_handler)

builder.add_node("urgent", urgent_handler)
builder.add_node("opportunities", opportunity_handler)
builder.add_node("action_required", action_handler)
builder.add_node("general", general_handler)
builder.add_node("fallback", fallback_handler)


builder.add_edge(START, "analyze")

builder.add_conditional_edges(
    "analyze",
    decide_after_analysis,
    {
        "fallback": "fallback",
        "route": "route"
    }
)

builder.add_conditional_edges(
    "route",
    lambda state: state["route"],
    {
        "manual_review": "manual_review",
        "urgent": "urgent",
        "opportunities": "opportunities",
        "action_required": "action_required",
        "general": "general"
    }
)


email_graph = builder.compile()