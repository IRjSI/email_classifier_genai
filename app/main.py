from src.intent_detector import detect_intent

email = """
Subject: Project Report

Hi, could you send me the latest project
report by tomorrow? I need it for the
client meeting.
"""

result = detect_intent(email)

print(result)