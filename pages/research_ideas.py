import streamlit as st
from utils.ui import page_header, back_to_features
from utils.pdf import clip_text
from utils.ai import ask_llm

page_header("💡", "Research Ideas", "Discover possible future research directions based on your paper.")
back_to_features()

if not st.session_state.paper_text:
    st.warning("Upload a paper from Features first."); st.stop()

if st.button("💡 Generate Research Ideas", use_container_width=True):
    result = ask_llm(f"""Based only on this paper, propose 8 realistic future research directions.
For each give:
1. Idea
2. Motivation
3. Possible methodology
4. Expected contribution

PAPER:
{clip_text(st.session_state.paper_text, 15000)}""", 1800)
    if result:
        st.markdown(f'<div class="result-card">{result}</div>', unsafe_allow_html=True)
    else:
        st.info("Add GROQ_API_KEY to generate research ideas.")
