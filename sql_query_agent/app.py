import streamlit as st
from agent import build_agent
from langchain_core.messages import HumanMessage, AIMessage

st.set_page_config(
    page_title="Product Assistant",
    layout="centered"
)

st.markdown("""
<style>
    .stApp {
        background: #0a0f1e;
        color: #e8eaf0;
    }

    .chat-header {
        text-align: center;
        padding: 2rem 0 1rem;
        border-bottom: 1px solid #1a2240;
        margin-bottom: 1.5rem;
    }

    .chat-header h1 {
        font-size: 2rem;
        font-weight: 700;
        color: #e8eaf0;
        margin-bottom: 0.3rem;
    }

    .chat-header p {
        color: #5a6a8a;
        font-size: 0.9rem;
    }

    .accent { color: #4d9fff; }

    /* Chat messages */
    .stChatMessage { background: transparent !important; }

    [data-testid="stChatMessageContent"] {
        background: #111827 !important;
        border: 1px solid #1e2d4a !important;
        border-radius: 12px !important;
        color: #e8eaf0 !important;
        font-size: 0.95rem !important;
        line-height: 1.6 !important;
        padding: 1rem 1.2rem !important;
    }

    /* User message bubble */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {
        background: #0d1f3c !important;
        border-color: #1e3a6a !important;
        padding: 1rem 1.2rem !important;
    }

    /* Input */
    .stChatInput textarea {
        background: #111827 !important;
        border: 1px solid #1e2d4a !important;
        border-radius: 12px !important;
        color: #e8eaf0 !important;
    }

    .stChatInput textarea:focus {
        border-color: #4d9fff !important;
        box-shadow: 0 0 0 2px rgba(77, 159, 255, 0.15) !important;
    }

    /* Spinner */
    .stSpinner > div { border-top-color: #4d9fff !important; }

    #MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="chat-header">
    <h1>Product <span class="accent">Assistant</span></h1>
    <p>Ask me about products, stock, prices, and availability</p>
</div>
""", unsafe_allow_html=True)

if "agent" not in st.session_state:
    st.session_state.agent = build_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Hi! I can help you find product information prices, stock levels, categories, and more. What are you looking for?"
    })

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask about products, stock, prices...")

# process input
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Searching..."):
            try:
                # conversation history for the agent
                history = []
                for msg in st.session_state.messages[1:]:  # skip greeting
                    if msg["role"] == "user":
                        history.append(HumanMessage(content=msg["content"]))
                    elif msg["role"] == "assistant":
                        history.append(AIMessage(content=msg["content"]))

                result = st.session_state.agent.invoke({"messages": history})

                # extract last non-tool AI message
                final_msg = None
                for msg in reversed(result["messages"]):
                    if hasattr(msg, "type") and msg.type == "ai" and msg.content:
                        if not hasattr(msg, "tool_calls") or not msg.tool_calls:
                            final_msg = msg.content
                            break

                if not final_msg:
                    final_msg = "Sorry, I couldn't find that information. Try rephrasing your question."

            except Exception as e:
                final_msg = f"Something went wrong: {str(e)}"

        st.markdown(final_msg)
        st.session_state.messages.append({"role": "assistant", "content": final_msg})