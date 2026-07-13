import os
from dotenv import load_dotenv
from google import genai

# Load API Key
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Initialize Gemini Client
client = genai.Client(api_key=api_key)

print("=" * 60)
print("📧 AI EMAIL WRITER USING GEMINI")
print("=" * 60)

# User Inputs
email = input("\nPaste the received email:\n\n")

print("\nEnter your instructions.")
print("Example: Reply professionally, accept the meeting invitation, and keep it under 100 words.")

user_prompt = input("\nYour Prompt: ")

tone = input("\nTone (Professional/Friendly/Formal): ")

length = input("\nLength (Short/Medium/Detailed): ")

# Final Prompt
prompt = f"""
You are an expert AI Email Assistant.

Generate a professional email reply.

User Instructions:
{user_prompt}

Tone:
{tone}

Reply Length:
{length}

Original Email:
{email}

Requirements:
- Reply only with the email.
- Use proper grammar.
- Be polite.
- Do not explain your reasoning.
- End professionally.
"""

# Generate Response
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

reply = response.text

print("\n" + "=" * 60)
print("AI GENERATED EMAIL")
print("=" * 60)
print(reply)

# Save as Markdown
markdown = f"""# AI Generated Email

## Original Email

{email}

---

## User Prompt

{user_prompt}

---

## Tone

{tone}

---

## Reply Length

{length}

---

## AI Generated Reply

{reply}
"""

with open("AI_Email_Reply.md", "w", encoding="utf-8") as file:
    file.write(markdown)

print("\n✅ Markdown file saved as: AI_Email_Reply.md")