from src.extractor import extract_information

email = """
Subject: Interview Invitation

We are pleased to invite you for a technical
interview at Acme Technologies on December 15,
2026, at 11:30 AM.

Please confirm your availability by December 12,
2026.
"""

result = extract_information(email)

print(result)