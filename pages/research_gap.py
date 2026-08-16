import streamlit as st
from utils.ui import page_header, back_to_features
from utils.pdf import extract_pdf, clip_text
from utils.ai import ask_llm

page_header("🔬", "Research Gap", "Identify limitations, missing areas and possible research gaps.")
back_to_features()

if not st.session_state.paper_text:
    st.warning("Upload Paper 1 from Features first."); st.stop()

st.success(f"Paper 1: {st.session_state.paper_name}")
uploaded2 = st.file_uploader("Upload a second paper for research-gap analysis", type=["pdf"], key="gap_second_pdf")

if uploaded2:
    try:
        text2, _ = extract_pdf(uploaded2)
        st.session_state.gap_second_text = text2
        st.session_state.gap_second_name = uploaded2.name
    except Exception as e:
        st.error(f"Could not read Paper 2: {e}")

if st.button("🔎 Find Research Gap", use_container_width=True):
    paper2 = st.session_state.get("gap_second_text", "")
    result = ask_llm(f"""Identify defensible research gaps from the supplied paper material.
Separate:
1. Explicit limitations
2. Missing areas
3. Methodological gaps
4. Dataset/generalization gaps
5. Future research opportunities

Do not invent unsupported claims.

PAPER 1:
{clip_text(st.session_state.paper_text, 11000)}

PAPER 2:
{clip_text(paper2, 11000) if paper2 else "No second paper supplied."}""", 1800)
    if result:
        st.markdown(f'<div class="result-card">{result}</div>', unsafe_allow_html=True)
    else:
        st.info("Add GROQ_API_KEY to perform AI-based research-gap analysis.")
