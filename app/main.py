from src.classifier import classify_email

email = """
Subject: Interview Invitation

We are pleased to invite you for a
technical interview this Friday.
Please confirm your availability.
"""

result = classify_email(email)

print(result)