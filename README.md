# BZP AI Assistant — BZP High School KPD

A student-built AI question-answering app. Ask questions in Telugu or English, receive clear explanations, and optionally search the web for current information with source links.

## Features

- Gemini-powered answers
- Optional live web search using Tavily
- Telugu and English responses
- Follow-up conversation context during the current session
- Clickable source links
- Custom dark interface designed for BZP High School KPD
- API keys stored in Streamlit Secrets, not in source code

## Technology

- Python
- Streamlit
- Google Gemini API
- Tavily Search API
- Requests

## Run locally

1. Install Python 3.10 or newer.
2. Clone this repository.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create `.streamlit/secrets.toml`:

   ```toml
   GEMINI_API_KEY = "your_gemini_api_key"
   TAVILY_API_KEY = "your_tavily_api_key"
   ```

   Gemini is required for AI answers. Tavily is optional; without it, the app can still answer from the AI model's general knowledge.

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Get API keys

- Gemini: https://aistudio.google.com/apikey
- Tavily: https://app.tavily.com/

Check each provider's current pricing, free-tier limits, and terms before use.

## Deploy on Streamlit Community Cloud

1. Push this project to GitHub.
2. Open https://share.streamlit.io/
3. Connect GitHub and select this repository.
4. Set the main file path to `app.py`.
5. In the app's **Settings → Secrets**, add:

   ```toml
   GEMINI_API_KEY = "your_gemini_api_key"
   TAVILY_API_KEY = "your_tavily_api_key"
   ```

6. Deploy.

Never commit real API keys or `secrets.toml` to GitHub.

## Notes

- Streamlit Community Cloud is a hosted app platform; GitHub Pages cannot run this Python Streamlit application.
- Chat history currently lives in the active Streamlit session. It is not a permanent account-based history.
- Search results are reference material. Always verify important information with the linked original sources.
