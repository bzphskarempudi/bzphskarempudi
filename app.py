import os
import streamlit as st
from ai_engine import generate_answer
from search_engine import search_web

st.set_page_config(
    page_title="BZP AI Assistant | BZP High School KPD",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

def get_secret(name: str) -> str:
    try:
        return str(st.secrets.get(name, "")).strip()
    except Exception:
        return os.getenv(name, "").strip()

GEMINI_API_KEY = get_secret("GEMINI_API_KEY")
TAVILY_API_KEY = get_secret("TAVILY_API_KEY")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
:root { --bg:#0b1020; --panel:#111a30; --line:rgba(164,180,220,.14); --muted:#9aa8c7; --text:#f4f6ff; --purple:#8b7cff; --cyan:#56d7e8; }
html, body, [data-testid="stAppViewContainer"] { background: radial-gradient(ellipse at 15% 0%, #1b2450 0%, #0b1020 42%, #080d19 100%); color:var(--text); font-family:'DM Sans',sans-serif; }
[data-testid="stHeader"] { background:transparent; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#10182d,#0b1222); border-right:1px solid var(--line); }
[data-testid="stSidebar"] * { color:var(--text); }
.block-container { max-width:1120px; padding-top:2.1rem; padding-bottom:4rem; }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; letter-spacing:-.035em; color:#f7f8ff; }
.brand-kicker { color:#a99fff; text-transform:uppercase; letter-spacing:.19em; font-size:.72rem; font-weight:700; }
.hero-title { font-family:'Space Grotesk',sans-serif; font-size:clamp(2.25rem,5vw,4.1rem); line-height:1.05; font-weight:700; letter-spacing:-.06em; margin:.45rem 0 .8rem; }
.gradient-text { background:linear-gradient(90deg,#b6aaff,#67dff0); -webkit-background-clip:text; background-clip:text; color:transparent; }
.hero-copy { color:#aab6d1; font-size:1.04rem; max-width:650px; line-height:1.7; }
.top-pill { display:inline-block; border:1px solid rgba(139,124,255,.35); color:#c8c0ff; background:rgba(139,124,255,.09); padding:.38rem .72rem; border-radius:99px; font-size:.76rem; }
.panel { background:linear-gradient(145deg,rgba(25,36,64,.92),rgba(15,23,42,.92)); border:1px solid var(--line); border-radius:20px; padding:1.15rem 1.25rem; }
.small-muted { color:var(--muted); font-size:.88rem; }
div[data-testid="stChatMessage"] { background:rgba(20,30,53,.72); border:1px solid var(--line); border-radius:18px; padding:1rem; }
div[data-testid="stChatInput"] textarea { background:#121c32 !important; color:#f7f8ff !important; border:1px solid rgba(139,124,255,.35) !important; border-radius:16px !important; }
.stButton button { border-radius:12px; border:1px solid rgba(139,124,255,.3); background:rgba(139,124,255,.10); color:#e9e6ff; font-weight:600; }
.stButton button:hover { border-color:#8b7cff; color:white; background:rgba(139,124,255,.2); }
div[data-testid="stAlert"] { border-radius:14px; }
a { color:#80ddec !important; }
hr { border-color:var(--line); }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="brand-kicker">BZP HIGH SCHOOL · KPD</div>', unsafe_allow_html=True)
    st.markdown("## 🎓 BZP AI")
    st.caption("A student-built AI question answering project.")
    st.divider()
    if st.button("＋  New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown("### Your conversations")
    if st.session_state.get("messages"):
        st.caption(f"{len(st.session_state.messages)} messages in this session")
        for msg in st.session_state.messages[-6:]:
            if msg["role"] == "user":
                st.markdown("• " + msg["content"][:42] + ("…" if len(msg["content"]) > 42 else ""))
    else:
        st.caption("Your recent questions will appear here.")
    st.divider()
    use_web = st.toggle("Search the web", value=True, help="Find current information and attach source links.")
    st.caption("Web search uses Tavily when an API key is configured.")
    st.markdown("---")
    st.markdown("**Built for learning.**")
    st.caption("BZP High School KPD · AI Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
st.markdown('<div class="brand-kicker">LEARN · EXPLORE · DISCOVER</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Curiosity starts with<br><span class="gradient-text">one good question.</span></div>', unsafe_allow_html=True)
st.markdown('<div class="hero-copy">Welcome to BZP AI Assistant. Ask questions, understand new topics, and explore information with helpful answers and source links.</div>', unsafe_allow_html=True)
st.markdown('<br><span class="top-pill">✦ AI-powered learning companion</span> &nbsp; <span class="top-pill">Telugu + English</span> &nbsp; <span class="top-pill">Source-backed answers</span>', unsafe_allow_html=True)
st.write("")

if not st.session_state.messages:
    st.markdown("### Try asking")
    suggestions = [
        "Explain photosynthesis in simple words",
        "What is Python and where is it used?",
        "భారత రాజ్యాంగం గురించి వివరించండి",
        "How does the internet work?",
    ]
    cols = st.columns(2)
    for idx, question in enumerate(suggestions):
        with cols[idx % 2]:
            if st.button("✧  " + question, key=f"suggest_{idx}", use_container_width=True):
                st.session_state.pending_question = question
                st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="🎓" if message["role"] == "assistant" else "🙂"):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander(f"Sources ({len(message['sources'])})"):
                for source in message["sources"]:
                    st.markdown(f"- [{source['title']}]({source['url']})")

question = st.chat_input("Ask anything… / ఏదైనా అడగండి…")
if not question and st.session_state.get("pending_question"):
    question = st.session_state.pop("pending_question")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user", avatar="🙂"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="🎓"):
        with st.spinner("Thinking and finding useful information…"):
            sources = []
            search_context = ""
            if use_web:
                if TAVILY_API_KEY:
                    try:
                        results = search_web(question, TAVILY_API_KEY)
                        sources = results
                        search_context = "\n\n".join(
                            f"Title: {x['title']}\nURL: {x['url']}\nContent: {x['content']}"
                            for x in results
                        )
                    except Exception as exc:
                        st.warning(f"Web search was unavailable: {exc}")
                else:
                    st.info("Add TAVILY_API_KEY in Streamlit Secrets to enable live web search. AI answers can still work.")
            if not GEMINI_API_KEY:
                answer = ("To enable AI answers, add your **GEMINI_API_KEY** in Streamlit → App settings → Secrets. "
                          "You can get an API key from [Google AI Studio](https://aistudio.google.com/apikey).")
            else:
                try:
                    history = st.session_state.messages[-9:-1]
                    answer = generate_answer(
                        question=question,
                        api_key=GEMINI_API_KEY,
                        search_context=search_context,
                        history=history,
                    )
                except Exception as exc:
                    answer = f"Sorry, I couldn't generate an answer right now.\n\n**Details:** {exc}"
        st.markdown(answer)
        if sources:
            with st.expander(f"🔎 Sources used ({len(sources)})", expanded=False):
                for item in sources:
                    st.markdown(f"**[{item['title']}]({item['url']})**")
                    st.caption(item["content"][:280])
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources,
    })
