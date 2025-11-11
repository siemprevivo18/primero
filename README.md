# Streamlit + Gemini Chat

A minimal Streamlit chat app powered by Google Gemini.

## Features
- Chat UI with history using `st.session_state`
- Sidebar controls for API key, model, temperature, top_p, and system prompt
- Streaming responses from Gemini
- Download chat as Markdown
- Simple context pruning

## Setup

1) Python 3.10+

2) Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

3) Provide your Gemini API key (recommended options):
- Streamlit Secrets (for deployments): set `GEMINI_API_KEY`
- Environment variable locally: set `GEMINI_API_KEY`
- Or enter the key in the app sidebar input

You can also copy `env.example` to `.env` and set `GEMINI_API_KEY` for local development. Note that `.env` is gitignored.

## Run

```powershell
streamlit run app/main.py
```

Go to http://localhost:8501 and start chatting.

## Notes
- Default model is `gemini-2.5-flash`. You can switch to `gemini-2.5-pro` (or 1.5 variants) in the sidebar.
- For multimodal/image support and advanced context management, see the roadmap in issues or extend `gemini_client.py`.
