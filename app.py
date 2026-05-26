import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

# -----------------------
# PAGE CONFIG
# -----------------------

st.set_page_config(
    page_title="CBSE AI Tutor",
    page_icon="🎓",
    layout="wide"
)

# -----------------------
# CUSTOM CSS
# -----------------------

st.markdown("""
<style>

.main {
    background-color: #0f172a;
}

.stChatMessage {
    border-radius: 15px;
    padding: 10px;
}

h1, h2, h3 {
    color: white;
}

</style>
""", unsafe_allow_html=True)

# -----------------------
# GROQ CLIENT
# -----------------------

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MEMORY_FILE = "memory.json"

SYSTEM_PROMPT = """
You are a CBSE Class 10 AI Tutor.

You MUST respond in this format:

📘 Topic:
(one line definition)

🧠 Explanation:
- bullet points only (max 5)

🔬 Key Points:
- 3 to 5 bullets

📌 Exam Tip:
- one important exam point

⚡ Summary:
- one line revision

RULES:
- NO paragraphs
- ONLY bullets
- very clean and exam-focused
- short and structured like revision notes
"""

# -----------------------
# MEMORY FUNCTIONS
# -----------------------

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f)

# -----------------------
# SIDEBAR
# -----------------------

st.sidebar.title("🎓 CBSE Tutor AI")

if st.sidebar.button("🆕 New Chat"):
    st.session_state.messages = []
    save_memory([])

st.sidebar.markdown("---")

st.sidebar.markdown("""
### Features
- 💬 AI Chat
- 📝 Mock Papers
- ⚡ Flashcards
- 📘 Study Guides
- 📊 Progress Tracking
""")

# -----------------------
# MAIN TITLE
# -----------------------

st.title("🎓 CBSE AI Tutor")

st.caption("Your personal Class 10 study assistant")

# -----------------------
# CHAT HISTORY
# -----------------------

if "messages" not in st.session_state:
    st.session_state.messages = load_memory()

# DISPLAY OLD MESSAGES

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------
# USER INPUT
# -----------------------

user_input = st.chat_input(
    "Ask anything about CBSE Class 10..."
)

if user_input:

    # SHOW USER MESSAGE

    st.chat_message("user").markdown(user_input)

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # PREPARE AI MESSAGES

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages += st.session_state.messages[-10:]

    # AI RESPONSE

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=messages
            )

            bot_reply = response.choices[0].message.content

            st.markdown(bot_reply)

    # SAVE MEMORY

    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })

    save_memory(st.session_state.messages)