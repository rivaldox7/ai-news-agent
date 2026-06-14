import streamlit as st
from langchain_ollama import OllamaLLM
from news_tool import get_top_news

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="AI News Agent",
    page_icon="🧠",
    layout="wide"
)

# ---------- HEADER ----------
st.title("🧠 AI Global News Agent")
st.caption("Powered by Gemma 3 + LangChain + NewsAPI")

llm = OllamaLLM(model="gemma3:4b")

# ---------- SESSION STATE ----------
if "messages" not in st.session_state:
    st.session_state.messages = []
if "news_text" not in st.session_state:
    st.session_state.news_text = ""
if "news_loaded" not in st.session_state:
    st.session_state.news_loaded = False


# ---------- SIDEBAR ----------
st.sidebar.header("⚙️ Controls")

category = st.sidebar.selectbox(
    "News Category",
    ["technology", "business", "sports", "health", "general"]
)

load_news = st.sidebar.button("🔄 Load News")


# ---------- LOAD NEWS ----------
if load_news:

    news = get_top_news(category)

    st.session_state.news_text = ""
    st.session_state.news_loaded = True

    st.session_state.messages.append(("system", f"Loaded {category} news"))

    st.subheader("📰 Latest Headlines")

    for article in news:
        st.write("•", article["title"])
        st.session_state.news_text += f"{article['title']} - {article['description']}\n"

    with st.spinner("🤖 Generating AI summary..."):
        summary = llm.invoke(
            f"""
You are a professional news analyst.

Summarize the following news clearly:

{st.session_state.news_text[:2000]}
"""
        )

    st.subheader("🧠 AI Summary")
    st.write(summary)


# ---------- DIVIDER ----------
st.divider()

# ---------- CHAT SECTION ----------
st.subheader("💬 Chat with AI about the news")

user_input = st.text_input("Ask something about the news")

col1, col2 = st.columns([1, 3])

with col1:
    ask = st.button("Send")

with col2:
    st.caption("Ask questions after loading news")


if ask:

    if not st.session_state.news_loaded:
        st.warning("Please load news first.")
    else:

        st.session_state.messages.append(("user", user_input))

        with st.spinner("Thinking..."):
            response = llm.invoke(
                f"""
You are a strict news assistant.

Use ONLY the news below:

{st.session_state.news_text}

Question:
{user_input}
"""
            )

        st.session_state.messages.append(("ai", response))


# ---------- CHAT HISTORY ----------
st.divider()
st.subheader("📜 Conversation")

for role, msg in st.session_state.messages:

    if role == "user":
        st.markdown(f"🧑 *You:* {msg}")

    elif role == "ai":
        st.markdown(f"🤖 *AI:* {msg}")

    else:
        st.markdown(f"ℹ️ {msg}")