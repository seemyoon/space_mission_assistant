import asyncio
import streamlit as st

from agents.run import Runner
from agents.exceptions import InputGuardrailTripwireTriggered

from agents_list.space_agent import space_agent


st.set_page_config(page_title="Space Mission Assistant", layout="centered")
st.title("Space Mission Assistant")

st.markdown(
    """
Ask about:
- space missions
- astronauts
- spacecraft specs
- recent discoveries  

Military secrets or classified tech are blocked.
"""
)

if "messages" not in st.session_state:
    st.session_state.messages = []


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "handled_by" in msg:
            st.caption(f"handled by: {msg['handled_by']}")


user_input = st.chat_input("Ask a question about space...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:

                conversation = []

                for msg in st.session_state.messages:
                    conversation.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })

                result = asyncio.run(
                    Runner.run(space_agent, conversation)
                )

                assistant_text = result.final_output
                handled_by = result.last_agent.name if result.last_agent else "unknown"

                st.markdown(assistant_text)
                st.caption(f"handled by: {handled_by}")

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": assistant_text,
                        "handled_by": handled_by,
                    }
                )

            except InputGuardrailTripwireTriggered:
                blocked_text = (
                    "This question is blocked because it involves "
                    "military secrets or classified technology."
                )
                st.error(blocked_text)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": blocked_text,
                        "handled_by": "guardrail",
                    }
                )
