# Meeting Notes AI

Turns messy meeting notes into a summary, action items with owners and deadlines, and open questions.

**Live demo:** [PASTE_YOUR_STREAMLIT_LINK_HERE](https://meeting-notes-ai-vtjxjkes4eur3hzmfele3k.streamlit.app/)

## Features
- Paste raw meeting notes and get structured output in seconds
- LLM returns strict JSON (summary, action items, open questions)
- Prompt is designed so the model never invents owners or deadlines
- "Try a sample" button and JSON download

## Tech
Python, Streamlit, Groq-hosted LLM, deployed on Streamlit Community Cloud

## My role
Solo project. I wrote the prompt and JSON schema, built the Streamlit interface, and deployed it.

## Run locally
    pip install -r requirements.txt
    set GROQ_API_KEY=your_key
    streamlit run app.py
