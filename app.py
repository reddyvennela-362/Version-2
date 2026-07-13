import os
from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Configure Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

# Streamlit UI
st.set_page_config(page_title="AI Email Writer", page_icon="📧")

st.title("📧 AI Email Writer using Gemini")

st.write("Generate professional email replies using AI.")

# User Inputs
email = st.text_area(
    "Paste the received email:",
    height=250
)

instructions = st.text_area(
    "Enter your instructions (Prompt):",
    placeholder="Example: Reply politely, accept the meeting invitation, and keep it under 100 words."
)

tone = st.selectbox(
    "Select Tone",
    [
        "Professional",
        "Friendly",
        "Formal",
        "Confident",
        "Apology",
        "Thank You"
    ]
)

length = st.selectbox(
    "Reply Length",
    [
        "Short",
        "Medium",
        "Detailed"
    ]
)

if st.button("Generate Email Reply"):

    if email.strip() == "":
        st.warning("Please paste the email.")
        st.stop()

    if instructions.strip() == "":
        st.warning("Please enter your instructions.")
        st.stop()

    prompt = f"""
You are an expert AI Email Assistant.

Generate a professional email reply.

User Instructions:
{instructions}

Tone:
{tone}

Reply Length:
{length}

Original Email:
{email}

Requirements:
- Reply only with the email.
- Maintain professional grammar.
- Do not explain anything.
- Keep the reply natural.
- End professionally.
"""

    with st.spinner("Generating Reply..."):
        response = llm.invoke(prompt)
        reply = response.content

    st.success("Email Generated Successfully!")

    st.subheader("Generated Reply")

    st.markdown(reply)

    markdown = f"""# AI Generated Email

## Original Email

{email}

---

## User Instructions

{instructions}

---

## Tone

{tone}

---

## Length

{length}

---

## AI Reply

{reply}
"""

    st.download_button(
        label="⬇ Download Markdown",
        data=markdown,
        file_name="AI_Email_Reply.md",
        mime="text/markdown"
    )
    print("\n")
    