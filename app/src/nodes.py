from src.graph_state import EmailState
from src.email_intelligence import analyze_email


def analyze_node(state: EmailState):

    try:

        analysis = analyze_email(state["email"])

        return {
            "analysis": analysis,
            "error": None
        }
    
    except Exception as e:

        return {
            "error": str(e),
            "route": "fallback"
        }
        

def route_node(state: EmailState):

    analysis = state["analysis"]

    classification = analysis.classification
    intent = analysis.intent

    if classification.confidence < 0.65:
        route = "manual_review"

    if classification.priority == "urgent":
        route = "urgent"

    elif classification.category == "opportunities":
        route = "opportunities"

    elif intent.action_required:
        route = "action_required"

    else:
        route = "general"

    return {
        "route": route
    }


def manual_review_handler(state: EmailState):

    print("Classification confidence is low.")
    print("Email requires manual review.")

    return {}


def urgent_handler(state: EmailState):
    print("Urgent email: Immediate attention required.")
    return {}


def opportunity_handler(state: EmailState):
    print("Email routed to opportunities.")
    return {}


def action_handler(state: EmailState):
    print("Email routed to action-required queue.")
    return {}


def general_handler(state: EmailState):
    print("Email routed to general queue.")
    return {}


def fallback_handler(state: EmailState):

    print("Email requires manual review.")

    print("Error:", state.get("error"))

    return {}