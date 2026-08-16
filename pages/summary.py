import streamlit as st
from utils.ui import page_header, back_to_features
from utils.pdf import clip_text
from utils.ai import ask_llm

page_header("📜", "AI Summary", "Understand lengthy research papers quickly with an AI-generated summary.")
back_to_features()

if not st.session_state.paper_text:
    st.warning("Upload a paper from Features first."); st.stop()

if st.button("✨ Generate AI Summary", use_container_width=True):
    result = ask_llm(f"""Summarize this research paper under:
- Background
- Problem
- Objective
- Methodology
- Dataset
- Results
- Key contribution
- Limitations
- Conclusion

PAPER:
{clip_text(st.session_state.paper_text, 16000)}""", 1800)
    if result:
        st.markdown(f'<div class="result-card">{result}</div>', unsafe_allow_html=True)
    else:
        st.info("Add GROQ_API_KEY to generate an AI summary.")
