# Local AI Chatbot

A lightweight local AI chatbot built using Python, Streamlit, and Ollama. It uses the Qwen3 1.7B language model to generate responses without requiring paid cloud AI APIs.

## Tech Stack
- Python
- Streamlit
- Ollama
- Qwen3 1.7B
- Requests

## Features
- Local LLM inference
- Interactive chat interface
- Conversation history during the session
- No paid AI API key required
- REST API integration with Ollama

## Prerequisites
- Python 3.10+
- Ollama
- Qwen3 1.7B model

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ollama-chatbot
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the model:

```bash
ollama pull qwen3:1.7b
```

Run the application:

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Architecture

Streamlit UI → Python Requests → Ollama REST API → Qwen3 LLM

## Important Notes
- No paid inference API key is required.
- Ollama must be installed and running locally.
- Model inference uses the host computer's resources.
- The application is configured for local development, not public deployment as-is.

## License
MIT