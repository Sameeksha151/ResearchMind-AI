import streamlit as st
from utils.ui import page_header, back_to_features
from utils.pdf import clip_text
from utils.ai import ask_llm

page_header("📄", "Paper Analysis", "Analyze the problem, methodology, data and contribution.")
back_to_features()

if not st.session_state.paper_text:
    st.warning("Upload a paper from Features first."); st.stop()

st.success(f"Paper: {st.session_state.paper_name}")
if st.button("📄 Analyze Paper", use_container_width=True):
    result = ask_llm(f"""Analyze this research paper under:
1. Research problem
2. Objective
3. Methodology
4. Dataset/data
5. Main contribution
6. Results
7. Strengths
8. Limitations
9. Future work

PAPER:
{clip_text(st.session_state.paper_text, 14000)}""", 1600)
    if result:
        st.markdown(f'<div class="result-card">{result}</div>', unsafe_allow_html=True)
    else:
        st.info("Add GROQ_API_KEY to enable AI analysis.")
