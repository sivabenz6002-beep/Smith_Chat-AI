import streamlit as st
from llm import get_llm_chain
import config

st.set_page_config(page_title="LangSmith Chatbot", layout="centered")

st.title("🤖 LangSmith Chatbot")
st.caption("LangChain + LangSmith + Groq")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

chain = get_llm_chain()

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.chat_history.append(("user", user_input))

    # ✅ NEW invoke format
    response = chain.invoke({"input": user_input})

    # Extract text
    response_text = response.content

    st.session_state.chat_history.append(("ai", response_text))

for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.write(message)