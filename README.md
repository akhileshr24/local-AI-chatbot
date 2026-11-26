# Local AI Chatbot

A lightweight local AI chatbot built with **Python, Streamlit, and Ollama**. It uses the **Qwen3 1.7B** language model to generate responses locally without requiring paid cloud AI APIs.

## Tech Stack

- Python
- Streamlit
- Ollama
- Qwen3 1.7B
- Requests

## Features

- Local LLM inference
- Interactive chat interface
- Session-based conversation history
- No paid AI API key required
- REST API integration with Ollama

## Prerequisites

- Python 3.10+
- Ollama installed and running
- Qwen3 1.7B model

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/akhileshr24/local-AI-chatbot.git
cd local-AI-chatbot
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the virtual environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Download the Ollama model**

```bash
ollama pull qwen3:1.7b
```

**6. Run the application**

```bash
streamlit run app.py
```

Open your browser at:

http://localhost:8501

## Architecture

```text
User
  ↓
Streamlit Chat Interface
  ↓
Python Requests
  ↓
Ollama REST API
  ↓
Qwen3 1.7B LLM
  ↓
Generated Response
```

## Important Notes

- No paid inference API key is required.
- Ollama must be installed and running locally.
- Model inference uses your computer's CPU/GPU and RAM.
- The application is designed for local development and is not configured for public deployment as-is.
- The model files are not included in this repository. Download them using Ollama.

## License

This project is licensed under the [MIT License](https://opensource.org/license/mit).