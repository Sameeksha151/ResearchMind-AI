import streamlit as st
from utils.ui import page_header, back_to_features
from utils.pdf import clip_text
from utils.ai import ask_llm

page_header("💬", "Paper Q&A", "Ask questions directly from your research paper.")
back_to_features()

if not st.session_state.paper_text:
    st.warning("Upload a paper from Features first."); st.stop()

st.success(f"Paper: {st.session_state.paper_name}")
question = st.text_input("Ask something about the paper", placeholder="What is the main contribution?")
if st.button("💬 Ask ResearchMind", use_container_width=True):
    if not question.strip():
        st.warning("Enter a question first.")
    else:
        result = ask_llm(f"Answer using only this paper.\nQuestion: {question}\n\nPaper:\n{clip_text(st.session_state.paper_text, 14000)}", 1200)
        if result:
            st.markdown(f'<div class="result-card">{result}</div>', unsafe_allow_html=True)
        else:
            st.info("Add GROQ_API_KEY to enable paper Q&A.")
