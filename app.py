import os
import json
import streamlit as st
from groq import Groq

st.set_page_config(page_title="Meeting Notes AI", page_icon="📝", layout="centered")
st.title("📝 Meeting Notes → Action Items")
st.caption("Paste messy notes. Get a summary, owners, and deadlines in seconds.")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SAMPLE = """Ravi will fix the login bug by Friday. We still need to decide on the database,
Postgres vs MongoDB. Meera to send the client update tomorrow. Budget approval is pending."""

PROMPT = """Turn meeting notes into JSON with exactly these keys:
"summary": list of max 3 short strings,
"action_items": list of objects with "task", "owner", "deadline" (use "Unassigned" / "Not set" if missing),
"open_questions": list of strings.
Use only information in the notes. Never invent owners or dates."""

if "notes" not in st.session_state:
    st.session_state.notes = ""

if st.button("Try a sample"):
    st.session_state.notes = SAMPLE

notes = st.text_area("Meeting notes", key="notes", height=220)

if st.button("Extract", type="primary") and notes.strip():
    with st.spinner("Analyzing..."):
        res = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": notes},
            ],
            response_format={"type": "json_object"},
            temperature=0.2,
        )
    data = json.loads(res.choices[0].message.content)

    st.subheader("Summary")
    for s in data.get("summary", []):
        st.write(f"- {s}")

    st.subheader("Action items")
    st.table(data.get("action_items", []))

    st.subheader("Open questions")
    for q in data.get("open_questions", []):
        st.write(f"- {q}")

    st.download_button("Download JSON", json.dumps(data, indent=2), "action_items.json")
