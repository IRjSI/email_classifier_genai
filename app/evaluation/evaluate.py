import json
import pandas as pd

from src.graph import email_graph


with open("evaluation/dataset.json") as f:
    dataset = json.load(f)


results = []

for item in dataset:

    output = email_graph.invoke({
        "email": item["email"]
    })

    analysis = output.get("analysis")

    if analysis is None:
        print(f"Email {item['id']} failed:", output.get("error"))
        continue

    classification = analysis.classification
    intent = analysis.intent

    results.append({
        "id": item["id"],

        "category_correct":
            classification.category == item["expected_category"],

        "priority_correct":
            classification.priority == item["expected_priority"],

        "intent_correct":
            intent.intent == item["expected_intent"],

        "action_correct":
            intent.action_required == item["expected_action_required"],

        "route_correct":
            output["route"] == item["expected_route"]
    })


df = pd.DataFrame(results)

print("\n--- Evaluation Results ---")

for column in df.columns:
    if column.endswith("_correct"):
        print(
            column,
            round(df[column].mean() * 100, 2),
            "%"
        )

df.to_csv("evaluation/results.csv", index=False)

total_emails = len(dataset)
successful = len(results)
failed = total_emails - successful

print(f"\nTotal emails: {total_emails}")
print(f"Successful: {successful}")
print(f"Failed: {failed}")
print(f"Failure rate: {failed / total_emails * 100:.2f}%")