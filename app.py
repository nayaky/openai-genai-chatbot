import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# 1. Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 2. Page & UI Design Configuration
st.set_page_config(page_title="GenAI Assistant", page_icon="🤖", layout="centered")
st.title("🤖 GenAI Chatbot")
st.caption("Powered by OpenAI & Streamlit")

# Sidebar for UI controls & customization
with st.sidebar:
    st.header("Settings")
    model = st.selectbox("Model", ["gpt-4o-mini", "gpt-4o"])
    system_prompt = st.text_area(
        "System Persona", 
        value="You are a helpful, concise AI assistant."
    )
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# 3. Initialize Chat History in Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Render Previous Messages in the UI
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Handle User Input & Stream OpenAI Response
if prompt := st.chat_input("Ask me anything..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate & stream assistant response
    with st.chat_message("assistant"):
        api_messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages
        
        stream = client.chat.completions.create(
            model=model,
            messages=api_messages,
            stream=True,
        )
        response = st.write_stream(stream)
        
    st.session_state.messages.append({"role": "assistant", "content": response})
