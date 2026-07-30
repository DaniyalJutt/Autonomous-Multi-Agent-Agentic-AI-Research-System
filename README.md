# Autonomous Multi-Agent Agentic AI Research System

ResearchMind is a Streamlit-based demo that coordinates multiple specialized LLM agents to gather, read, synthesize, and critique research on a given topic. It demonstrates a simple multi-agent pipeline built with LangChain-style components.

Key features

- Search Agent: finds recent, relevant sources (via Tavily search tool).
- Reader Agent: scrapes a selected URL and extracts main text content.
- Writer Chain: drafts a structured research report (Introduction, Key Findings, Conclusion, Sources).
- Critic Chain: scores and provides actionable feedback on the report.
- Streamlit UI with a polished dark theme and download button for the final .md report.

Repository layout

- app.py         — Streamlit UI and pipeline orchestration
- agents.py      — LLM/agent and chain definitions (writer & critic prompts)
- tools.py       — Web search and scraping tool wrappers
- pipeline.py    — (optional) pipeline utilities
- requirements.txt — Python dependencies

Quick start

1. Clone the repository

   git clone https://github.com/DaniyalJutt/Autonomous-Multi-Agent-Agentic-AI-Research-System.git
   cd Autonomous-Multi-Agent-Agentic-AI-Research-System

2. Create and activate a virtual environment (recommended)

   python -m venv .venv
   source .venv/bin/activate  # macOS / Linux
   .venv\Scripts\activate     # Windows

3. Install dependencies

   pip install -r requirements.txt

4. Create a .env file in the project root with your API keys (example):

   TAVILY_API_KEY=your_tavily_api_key_here
   # If you use another LLM provider, add its credentials as needed (e.g. GROQ/OpenAI).

5. Run the app

   streamlit run app.py

Notes and configuration

- The repo currently uses Tavily for web search (tools.py) and langchain_groq.ChatGroq as the LLM in agents.py. Adjust these to your preferred tools/LLMs.
- If you don't have a Tavily API key, the Search Agent will fail; replace the web_search tool with another search provider or a simple mock while testing.
- The scraping tool (scrape_url) performs simple HTML cleaning using BeautifulSoup and returns the first ~3000 characters — update as needed for more robust extraction.

Security & privacy

- Do not commit secret keys to the repository. Use a local .env or environment variables when deploying.

Contributing

- Contributions welcome. Open an issue or submit a PR with improvements (better scraping, more robust prompts, unit tests, CI).

License

- Add a license as needed (MIT/Apache/BSD), this repo does not include a license file by default.
