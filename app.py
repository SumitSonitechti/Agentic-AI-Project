import streamlit as st
from agent import run_agent

st.set_page_config(
    page_title="AgentX Gemini",
    page_icon="✨",
    layout="centered"
)

st.title("✨ AgentX")
st.subheader("Gemini Autonomous AI Assistant")

st.caption("Powered by Google Gemini API")

if "history" not in st.session_state:
    st.session_state.history = []

for role, message in st.session_state.history:

    with st.chat_message(role):
        st.markdown(message)

user_input = st.chat_input(
    "Give your AI agent a task..."
)

if user_input:

    st.session_state.history.append(
        ("user", user_input)
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Gemini Agent is working..."):

            try:
                answer = run_agent(user_input)

                st.markdown(answer)

                st.session_state.history.append(
                    ("assistant", answer)
                )

            except Exception as e:
                st.error(f"Error: {e}")