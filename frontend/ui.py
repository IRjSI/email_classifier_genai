import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "app"))

try:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass

from src.graph import email_graph # type: ignore

import streamlit as st


st.set_page_config(
    page_title="Email Intelligence",
    page_icon="📧",
    layout="wide"
)

st.title("📧 Email Intelligence")
st.caption("AI-powered email analysis and intelligent routing")

st.divider()

st.subheader("Analyze an email")

email = st.text_area(
    "Paste your email",
    height=250,
    placeholder="Subject: Interview Invitation\n\nPaste the email content here..."
)

analyze_button = st.button(
    "Analyze Email",
    type="primary",
    use_container_width=True
)

if analyze_button:
    if not email.strip():
        st.warning("Please enter an email first.")

    else:
        with st.spinner("Analyzing email..."):
            result = email_graph.invoke({
                "email": email
            })

        st.success("Analysis completed!")
        st.json(result.get("analysis").model_dump())
        st.write("Selected route:", result.get("route"))
