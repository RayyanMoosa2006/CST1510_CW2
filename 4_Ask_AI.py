
import streamlit as st

from groq import APIError

from app_model.db import get_connection
from app_model.ai import ask_ai
from app_model.session import require_login, show_sidebar


st.set_page_config(
    page_title="Ask AI",
    page_icon="🤖",
    layout="wide"
)


# Protect the page
require_login()
show_sidebar()


st.title("Weather AI Assistant")

st.write(
    "Ask questions about the weather data "
    "stored in your database."
)

st.caption(
    "Weather records and chat messages are sent "
    "to Groq to generate answers."
)


# Read the API key
try:
    api_key = st.secrets["GROQ_API_KEY"]

except (KeyError, FileNotFoundError):

    st.error("Groq API key is missing.")
    st.stop()


# Create conversation history
if "chat_history" not in st.session_state:

    st.session_state["chat_history"] = []


# Clear the conversation
if st.sidebar.button("Clear conversation"):

    st.session_state["chat_history"] = []
    st.rerun()


# Example questions
with st.expander("Example questions"):

    st.write("What is the average temperature?")
    st.write("When is the temperature highest?")
    st.write("What is the average humidity?")
    st.write("How many weather records are available?")
    st.write("Summarise the weather data in Dubai.")


# Display previous messages
for message in st.session_state["chat_history"]:

    with st.chat_message(message["role"]):

        st.write(message["content"])


# Get the user's question
question = st.chat_input(
    "Ask a question about your weather data...",
    max_chars=1000
)


if question:

    # Save the user's message
    st.session_state["chat_history"].append({
        "role": "user",
        "content": question
    })


    # Display the user's message
    with st.chat_message("user"):

        st.write(question)


    # Generate an AI answer
    with st.chat_message("assistant"):

        with st.spinner("Analysing weather data..."):

            conn = get_connection()

            try:

                answer = ask_ai(
                    conn,
                    api_key,
                    st.session_state["chat_history"]
                )

            except APIError:

                answer = (
                    "Unable to connect to the AI service. "
                    "Please check your API key, model "
                    "availability and usage limits."
                )

            finally:

                conn.close()


        st.write(answer)


    # Save the AI answer
    st.session_state["chat_history"].append({
        "role": "assistant",
        "content": answer
    })


st.caption(
    "AI-generated answers may contain errors. "
    "Verify important information using the Data page."
)
