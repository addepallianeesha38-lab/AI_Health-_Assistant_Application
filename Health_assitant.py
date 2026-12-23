import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

st.set_page_config(page_title="Health Assistant", page_icon=":hospital:")

load_dotenv()
key = os.getenv("GROQ_API_KEY")
if not key:
    st.error("API key not found. Check your .env file.")
    st.stop()
client = Groq(api_key=key)

SYSTEM_PROMPT = """You are a health assistant. Use simple English.
Answer only health questions. You may reply to greetings.
For any other topic, say only: 'I can answer only health questions.'
Do not diagnose or give medicine doses.
For emergencies, tell the user to call 108.
End medical guidance with: 'Disclaimer: This is general information, not medical advice. Please see a doctor.'"""

st.title(":hospital: Health Assistant")
st.warning("This is not a doctor. In an emergency, call 108.")

# Memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Show old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a health question")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    conversation = [{"role": "system", "content": SYSTEM_PROMPT}]
    conversation.extend(st.session_state.messages)

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=conversation,
            temperature=0.3,
            max_tokens=1024
        )
        answer = response.choices[0].message.content

        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})

    except Exception as e:
        st.error(f"Unable to get a response: {e}")