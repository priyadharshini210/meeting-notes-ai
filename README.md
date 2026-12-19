# 📝 Meeting Notes AI

Turn messy meeting notes into a clean summary, action items with owners and deadlines, and open questions in seconds.

**🔗 Live demo:** https://meeting-notes-ai-vtjxjkes4eur3hzmfele3k.streamlit.app

## Problem
After a meeting, notes are scattered and unclear. Nobody remembers who owns what or when it is due. This app extracts that structure automatically from raw notes.

## Features
- Paste raw meeting notes and get structured output
- Short summary (maximum 3 points)
- Action items table with task, owner and deadline
- Open questions list
- Missing owners or deadlines are shown as "Unassigned" or "Not set" instead of being guessed
- "Try a sample" button for a quick demo
- Download the result as JSON

## How it works
1. The user pastes meeting notes into the Streamlit interface.
2. The notes are sent to an LLM (hosted on Groq) with a system prompt that enforces a strict JSON schema.
3. The prompt tells the model to use only information present in the notes and never invent owners or dates.
4. The JSON response is parsed and displayed as a summary, a table and a list.

## Tech stack
| Area | Tools |
|---|---|
| Language | Python |
| UI | Streamlit |
| LLM | Groq API (hosted open model) |
| Output format | Prompt-enforced JSON |
| Deployment | Streamlit Community Cloud |

## My role
Solo project. I did all of the following myself:
- Wrote the prompt and the JSON schema for the output
- Built the Streamlit interface, including the sample input and JSON download
- Handled API key security using environment variables and Streamlit secrets
- Deployed the app on Streamlit Community Cloud

## Run locally
```bash
git clone https://github.com/priyadharshini210/meeting-notes-ai.git
cd meeting-notes-ai
pip install -r requirements.txt
```

Set your Groq API key (get one free at console.groq.com):

```bash
# Windows PowerShell
$env:GROQ_API_KEY="your_key_here"

# Mac / Linux
export GROQ_API_KEY="your_key_here"
```

Run the app:

```bash
streamlit run app.py
```

## Limitations
- Output quality depends on how clear the input notes are
- Very long notes may exceed the model's context limit
- Dates like "tomorrow" or "Friday" are kept as written, not converted to calendar dates

## Future improvements
- Upload audio and transcribe it with Whisper
- Convert relative dates to real calendar dates
- Export action items to Google Calendar or Trello
