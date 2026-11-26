
import requests
import streamlit as st


# -----------------------------
# Configuration
# -----------------------------

OLLAMA_API_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:1.7b"
REQUEST_TIMEOUT = 300


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Local AI Chatbot",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 Local AI Chatbot")
st.caption("Powered by Python, Streamlit and Ollama")


# -----------------------------
# Session State
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# -----------------------------
# AI Service
# -----------------------------

def generate_response(messages: list[dict]) -> str:
    """Generate an AI response using the local Ollama model."""

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
    }

    response = requests.post(
        OLLAMA_API_URL,
        json=payload,
        timeout=REQUEST_TIMEOUT,
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]


# -----------------------------
# Display Chat History
# -----------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# -----------------------------
# Chat Input
# -----------------------------

if prompt := st.chat_input("Ask me anything..."):

    user_message = {
        "role": "user",
        "content": prompt,
    }

    st.session_state.messages.append(user_message)

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:
                answer = generate_response(
                    st.session_state.messages
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                })

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to Ollama. "
                    "Please check whether Ollama is running."
                )

            except requests.exceptions.Timeout:
                st.error("The AI response timed out.")

            except requests.exceptions.HTTPError as error:
                st.error(f"Ollama returned an HTTP error: {error}")

            except (KeyError, ValueError):
                st.error("Invalid response received from Ollama.")

            except requests.exceptions.RequestException as error:
                st.error(f"Request failed: {error}")
