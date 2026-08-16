import streamlit as st
from utils.ui import setup_page, top_navigation, theme_button

# ============================================================
# INITIALIZE SESSION STATE
# ============================================================

if "paper_text" not in st.session_state:
    st.session_state["paper_text"] = ""

if "paper_name" not in st.session_state:
    st.session_state["paper_name"] = ""

if "paper_file" not in st.session_state:
    st.session_state["paper_file"] = None

if "paper_pages" not in st.session_state:
    st.session_state["paper_pages"] = 0

if "paper_words" not in st.session_state:
    st.session_state["paper_words"] = 0

if "dark_mode" not in st.session_state:
    st.session_state["dark_mode"] = False
st.set_page_config(
    page_title="ResearchMind AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

defaults = {
    "dark_mode": False,
    "paper_text": "",
    "paper_name": "",
    "paper_pages": 0,
    "paper_words": 0,
    "second_paper_text": "",
    "second_paper_name": "",
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

setup_page()
top_navigation()

st.markdown('<div class="rm-theme-wrap">', unsafe_allow_html=True)
theme_button()
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="eyebrow">AI RESEARCH WORKSPACE</div>
    <h1>ResearchMind AI</h1>
    <p>
        AI-powered research paper intelligence assistant for understanding,
        analyzing and discovering insights from academic papers.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="section-card">
    <h2>🔎 Turn Research Papers Into Insights</h2>
    <p>
        Upload a research paper and use specialized tools for paper analysis,
        Q&amp;A, technology detection, AI summarization, research ideas,
        paper comparison and research-gap discovery.
    </p>
</div>
""", unsafe_allow_html=True)

cards = [
    ("📄", "Understand Papers", "Extract and organize useful information from PDF research papers."),
    ("🤖", "Use AI Assistance", "Ask questions, summarize content and generate research insights."),
    ("🔬", "Discover Research", "Compare papers, detect technologies and explore research gaps."),
    ("🎯", "Focus on Key Findings", "Quickly identify objectives, methods, results and contributions."),
    ("📊", "Organize Information", "Turn long academic documents into structured research notes."),
    ("💡", "Find New Directions", "Generate possible future work and research opportunities."),
]

cols = st.columns(3, gap="large")
for i, (icon, title, text) in enumerate(cards):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="mini-card">
            <div class="mini-icon">{icon}</div>
            <h3>{title}</h3>
            <p>{text}</p>
        </div>
        """, unsafe_allow_html=True)
    if i == 2:
        st.markdown("<br>", unsafe_allow_html=True)
        cols = st.columns(3, gap="large")

st.markdown("<br>", unsafe_allow_html=True)

if st.button("✨ Open Research Workspace", use_container_width=True, type="primary"):
    st.switch_page("pages/features.py")

st.markdown("""
<div class="section-card">
    <h2>🚀 Simple Research Workflow</h2>
    <p><b>1.</b> Upload your PDF &nbsp; → &nbsp;
       <b>2.</b> Choose a research tool &nbsp; → &nbsp;
       <b>3.</b> Analyze, summarize or compare &nbsp; → &nbsp;
       <b>4.</b> Discover useful research insights.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    <b>📚 ResearchMind AI</b><br>
    AI-powered Research Paper Intelligence Assistant<br><br>
    Built for smarter and faster research.
</div>
""", unsafe_allow_html=True)
