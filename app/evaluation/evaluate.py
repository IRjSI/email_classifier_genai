import json
from src.classifier import classify_email

with open("data/evaluation_emails.json") as f:
    dataset = json.load(f)

category_correct = 0
priority_correct = 0

for item in dataset:
    
    prediction = classify_email(item["email"])

    category_match = (prediction.category == item["expected_category"])

    priority_match = (prediction.priority == item["expected_priority"])

    if not priority_match:
        print("\nMISCLASSIFICATION")
        print("Email:", item["email"])
        print("Expected:", item["expected_priority"])
        print("Predicted:", prediction.priority)
        print("Explanation:", prediction.explanation)

    category_correct += category_match
    priority_correct += priority_match

    print(f"\nEmail ID: {item['id']}")
    print("Predicted:", prediction.category, prediction.priority)
    print("Expected:", item["expected_category"], item["expected_priority"])

print("\n--- Evaluation Results ---")

print(
    "Category Accuracy:",
    category_correct / len(dataset) * 100
)

print(
    "Priority Accuracy:",
    priority_correct / len(dataset) * 100
)