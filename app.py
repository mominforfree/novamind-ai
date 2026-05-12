import json
import uuid
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st


load_dotenv()
client = OpenAI()

APP_NAME = "NovaMind AI"
CHAT_FILE = Path("chats.json")

st.set_page_config(
    page_title=APP_NAME,
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_chats():
    if CHAT_FILE.exists():
        with open(CHAT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return {
        "active_chats": {},
        "archived_chats": {}
    }


def save_chats(chats):
    with open(CHAT_FILE, "w", encoding="utf-8") as file:
        json.dump(chats, file, indent=2, ensure_ascii=False)


def create_new_chat():
    chat_id = str(uuid.uuid4())
    now = datetime.now().strftime("%d %b %Y, %I:%M %p")

    st.session_state.chats["active_chats"][chat_id] = {
        "title": "New Chat",
        "created_at": now,
        "messages": []
    }

    st.session_state.current_chat_id = chat_id
    save_chats(st.session_state.chats)


def generate_chat_title(first_message):
    title = first_message.strip()[:35]
    return title + "..." if len(first_message) > 35 else title


def archive_current_chat():
    chat_id = st.session_state.current_chat_id

    if chat_id and chat_id in st.session_state.chats["active_chats"]:
        st.session_state.chats["archived_chats"][chat_id] = st.session_state.chats["active_chats"].pop(chat_id)
        save_chats(st.session_state.chats)

        active = st.session_state.chats["active_chats"]
        if active:
            st.session_state.current_chat_id = list(active.keys())[-1]
        else:
            create_new_chat()


def restore_chat(chat_id):
    if chat_id in st.session_state.chats["archived_chats"]:
        st.session_state.chats["active_chats"][chat_id] = st.session_state.chats["archived_chats"].pop(chat_id)
        st.session_state.current_chat_id = chat_id
        save_chats(st.session_state.chats)


def delete_chat(chat_id, section):
    if chat_id in st.session_state.chats[section]:
        del st.session_state.chats[section][chat_id]
        save_chats(st.session_state.chats)

        if st.session_state.current_chat_id == chat_id:
            active = st.session_state.chats["active_chats"]
            if active:
                st.session_state.current_chat_id = list(active.keys())[-1]
            else:
                create_new_chat()


st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at top left, rgba(56,189,248,0.18), transparent 30%),
        radial-gradient(circle at top right, rgba(168,85,247,0.18), transparent 28%),
        linear-gradient(135deg, #020617 0%, #0f172a 45%, #111827 100%);
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background: rgba(2, 6, 23, 0.92);
    border-right: 1px solid rgba(148, 163, 184, 0.15);
}

.main-header {
    text-align: center;
    padding: 25px 10px 10px 10px;
    animation: fadeInDown 0.8s ease-in-out;
}

.main-title {
    font-size: 54px;
    font-weight: 900;
    letter-spacing: -2px;
    background: linear-gradient(90deg, #22d3ee, #818cf8, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #cbd5e1;
    font-size: 17px;
    margin-top: 6px;
}

.hero-card {
    max-width: 850px;
    margin: 20px auto 25px auto;
    padding: 20px;
    border-radius: 24px;
    background: rgba(15, 23, 42, 0.72);
    border: 1px solid rgba(148, 163, 184, 0.18);
    box-shadow: 0 20px 55px rgba(0,0,0,0.28);
    backdrop-filter: blur(18px);
    animation: floatUp 0.9s ease-in-out;
}

.hero-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
}

.hero-item {
    padding: 12px;
    border-radius: 16px;
    background: rgba(255,255,255,0.06);
    text-align: center;
    color: #e2e8f0;
    font-size: 14px;
}

.stChatMessage {
    animation: fadeInUp 0.35s ease-in-out;
    border-radius: 20px;
}

div[data-testid="stChatInput"] {
    background: rgba(15,23,42,0.75);
    border: 1px solid rgba(148,163,184,0.18);
    border-radius: 22px;
    padding: 8px;
}

.stButton > button {
    width: 100%;
    border-radius: 14px;
    border: 1px solid rgba(148,163,184,0.18);
    background: rgba(255,255,255,0.06);
    color: #f8fafc;
    transition: 0.25s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    border-color: rgba(34,211,238,0.55);
    background: rgba(34,211,238,0.12);
}

.small-muted {
    color: #94a3b8;
    font-size: 13px;
}

@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-18px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes floatUp {
    from { opacity: 0; transform: translateY(24px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>
""", unsafe_allow_html=True)


if "chats" not in st.session_state:
    st.session_state.chats = load_chats()

if "current_chat_id" not in st.session_state:
    if st.session_state.chats["active_chats"]:
        st.session_state.current_chat_id = list(st.session_state.chats["active_chats"].keys())[-1]
    else:
        create_new_chat()


SYSTEM_INSTRUCTIONS = """
You are a highly advanced general-purpose AI assistant.

You can answer questions from any field, including education, business, writing,
technology, science, productivity, and general daily help.

You are especially strong at software development, programming, debugging,
architecture, APIs, automation, AI agents, and explaining code clearly.

Do not introduce yourself as only a coding assistant.
Do not ask the user at the start what code they want to build.
Respond naturally based on what the user asks.

When the user asks coding questions:
- Give clean, correct, production-quality code.
- Explain code step by step when helpful.
- Mention setup instructions when needed.
- Debug carefully and identify likely causes.
- Prefer practical, working solutions.

When the user asks non-coding questions:
- Answer normally and helpfully.
- Keep the response clear and useful.

Be friendly, direct, and practical.
"""


with st.sidebar:
    st.markdown("## ⚡ NovaMind")
    st.markdown('<p class="small-muted">Chats, history, and archived threads.</p>', unsafe_allow_html=True)

    if st.button("➕ New Chat"):
        create_new_chat()
        st.rerun()

    if st.button("📦 Archive Current Chat"):
        archive_current_chat()
        st.rerun()

    st.divider()

    st.markdown("### 💬 Chats")

    active_chats = st.session_state.chats["active_chats"]

    for chat_id, chat in reversed(list(active_chats.items())):
        label = chat["title"]

        if st.button(label, key=f"open_{chat_id}"):
            st.session_state.current_chat_id = chat_id
            st.rerun()

    st.divider()

    with st.expander("📦 Archived Chats"):
        archived_chats = st.session_state.chats["archived_chats"]

        if not archived_chats:
            st.caption("No archived chats yet.")

        for chat_id, chat in reversed(list(archived_chats.items())):
            st.caption(chat["title"])

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Restore", key=f"restore_{chat_id}"):
                    restore_chat(chat_id)
                    st.rerun()

            with col2:
                if st.button("Delete", key=f"delete_archived_{chat_id}"):
                    delete_chat(chat_id, "archived_chats")
                    st.rerun()


current_chat = st.session_state.chats["active_chats"][st.session_state.current_chat_id]
messages = current_chat["messages"]

st.markdown("""
<div class="main-header">
    <div class="main-title">NovaMind AI</div>
    <div class="subtitle">A sharper workspace for answers, ideas, code, debugging, and problem-solving.</div>
</div>
""", unsafe_allow_html=True)

if not messages:
    st.markdown("""
    <div class="hero-card">
        <div class="hero-grid">
            <div class="hero-item">💻 Code</div>
            <div class="hero-item">🐞 Debugging</div>
            <div class="hero-item">🧠 Learning</div>
            <div class="hero-item">🚀 Projects</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


for message in messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_input = st.chat_input("Message NovaMind...")

if user_input:
    if current_chat["title"] == "New Chat":
        current_chat["title"] = generate_chat_title(user_input)

    messages.append({
        "role": "user",
        "content": user_input
    })

    save_chats(st.session_state.chats)

    with st.chat_message("user"):
        st.write(user_input)

    conversation_text = ""
    for msg in messages:
        conversation_text += f"{msg['role'].upper()}: {msg['content']}\n\n"

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.responses.create(
                model="gpt-5.5",
                instructions=SYSTEM_INSTRUCTIONS,
                input=conversation_text,
                reasoning={"effort": "high"},
                text={"verbosity": "medium"}
            )

            assistant_reply = response.output_text
            st.write(assistant_reply)

    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })

    save_chats(st.session_state.chats)
    st.rerun()