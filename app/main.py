from src.graph import email_graph

email = """
Subject: Interview Invitation

We would like to discuss something interesting with you. Let us know when you're available
"""


result = email_graph.invoke({
    "email": email
})

print("\nSelected route:", result["route"])

if result.get("analysis"):
    print("\nAnalysis:")
    print(result["analysis"].model_dump_json(indent=2))

if result.get("error"):
    print("\nProcessing Error:")
    print(result["error"])