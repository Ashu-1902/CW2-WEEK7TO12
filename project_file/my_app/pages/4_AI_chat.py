import streamlit as st
from openai import OpenAI
from myapp.utils.ui import set_app_theme

set_app_theme()


if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("You must log in first")
    st.stop()

# Initialize OpenAI Client using Streamlit secrets
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# Page configuration
st.set_page_config(
    page_title="ChatGPT Assistant",
    page_icon="🤖",
    layout="wide"
)

# Title
st.title("🤖 ChatGPT - OpenAI API")
st.caption("Powered by GPT-4.1-mini")

# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar with controls
with st.sidebar:
    st.subheader("⚙️ Chat Controls")

    # Count messages (excluding system)
    message_count = len([m for m in st.session_state.messages if m["role"] != "system"])
    st.metric("Messages", message_count)

    # Clear chat button
    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    # Model selection
    model = st.selectbox(
        "Model",
        ["gpt-4.1-mini"],
        index=0
    )

    # Temperature slider
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=2.0,
        value=1.0,
        step=0.1,
        help="Higher values make output more random"
    )

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
prompt = st.chat_input("Say something...")

if prompt:
    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # AI response with streaming
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            container = st.empty()
            full_reply = ""

            # streaming response from OpenAI
            completion = client.chat.completions.create(
                model=model,
                messages=st.session_state.messages,
                temperature=temperature,
                stream=True
            )

            for chunk in completion:
                delta = chunk.choices[0].delta
                if delta.content:
                    full_reply += delta.content
                    container.markdown(full_reply + "▌")  # typing cursor effect

            # Final response
            container.markdown(full_reply)

    # Save assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": full_reply
    })
