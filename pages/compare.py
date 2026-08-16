import streamlit as st
from utils.ui import page_header, back_to_features
from utils.pdf import extract_pdf, clip_text
from utils.ai import ask_llm

page_header("⚖️", "Compare Papers", "Compare two research papers side by side and identify similarities and differences.")
back_to_features()

if not st.session_state.paper_text:
    st.warning("Upload Paper 1 from Features first."); st.stop()

st.success(f"Paper 1: {st.session_state.paper_name}")
uploaded2 = st.file_uploader("Upload Paper 2", type=["pdf"], key="compare_second_pdf")

if uploaded2:
    try:
        text2, pages2 = extract_pdf(uploaded2)
        st.session_state.second_paper_text = text2
        st.session_state.second_paper_name = uploaded2.name
        st.session_state.second_paper_pages = pages2
    except Exception as e:
        st.error(f"Could not read Paper 2: {e}")

if st.session_state.second_paper_text:
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown(f'<div class="compare-box"><div class="compare-title">📄 Paper 1</div><b>{st.session_state.paper_name}</b><br><br>Pages: {st.session_state.paper_pages}<br>Words: {st.session_state.paper_words:,}</div>', unsafe_allow_html=True)
        with st.expander("Read Paper 1"):
            st.text(clip_text(st.session_state.paper_text, 7000))
    with right:
        words2 = len(st.session_state.second_paper_text.split())
        pages2 = st.session_state.get("second_paper_pages", 0)
        st.markdown(f'<div class="compare-box"><div class="compare-title">📄 Paper 2</div><b>{st.session_state.second_paper_name}</b><br><br>Pages: {pages2}<br>Words: {words2:,}</div>', unsafe_allow_html=True)
        with st.expander("Read Paper 2"):
            st.text(clip_text(st.session_state.second_paper_text, 7000))

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("⚖️ Compare Papers", use_container_width=True):
        result = ask_llm(f"""Compare these papers under:
- Research problem
- Objectives
- Methodology
- Dataset/data
- Algorithms/models
- Main contributions
- Results
- Strengths
- Limitations
- Similarities
- Differences
- Combined future direction

PAPER 1:
{clip_text(st.session_state.paper_text, 11000)}

PAPER 2:
{clip_text(st.session_state.second_paper_text, 11000)}""", 1900)
        if result:
            st.markdown(f'<div class="result-card">{result}</div>', unsafe_allow_html=True)
        else:
            st.info("Add GROQ_API_KEY to enable semantic AI comparison.")
else:
    st.info("Upload Paper 2 to see the two papers side by side.")
