import streamlit as st
from utils.ui import page_header

page_header(
    "ℹ️",
    "About ResearchMind AI",
    "A focused workspace for faster and smarter research-paper understanding."
)
st.markdown("""
<div class="section-card">
    <h2>📚 What is ResearchMind AI?</h2>
    <p>
        ResearchMind AI is a student-friendly research assistant that converts
        research papers into structured insights using PDF extraction and
        optional generative AI.
    </p>
</div>
""", unsafe_allow_html=True)

rows = [
    (
        ("🎯", "Project Objective",
         "Reduce the time students spend understanding lengthy academic papers "
         "while keeping the original paper as the primary source."),
        ("⚙️", "How It Works",
         "Upload a PDF on the Features page. The application extracts its text "
         "and makes it available to the selected research tools.")
    ),
    (
        ("🧰", "Main Features",
         "Paper Analysis, Paper Q&A, Technology Detection, AI Summary, "
         "Research Ideas, Compare Papers and Research Gap analysis."),
        ("🎓", "Who Can Use It?",
         "Designed for students, project teams, academic researchers and "
         "learners who need structured assistance while reading technical papers.")
    ),
    (
        ("🔐", "Data & AI",
         "PDF text extraction is performed locally. AI requests are made only "
         "when a Groq API key is configured."),
        ("🔮", "Future Enhancements",
         "Possible extensions include citation analysis, semantic search across "
         "many papers, literature-review assistance, research trends and knowledge graphs.")
    )
]

for row in rows:
    c1, c2 = st.columns(2, gap="large")
    for col, item in zip((c1, c2), row):
        icon, title, text = item
        with col:
            st.markdown(f"""
            <div class="mini-card" style="min-height:220px;">
                <div class="mini-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{text}</p>
            </div>
            """, unsafe_allow_html=True)
    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

st.markdown("""
<div class="section-card">
    <h2>🚀 Research Made Simpler</h2>
    <p>
        ResearchMind AI brings common paper-understanding tasks into one
        workspace so you can move from <b>reading</b> to <b>analysis</b> to
        <b>research discovery</b> more efficiently.
    </p>
</div>
""", unsafe_allow_html=True)
