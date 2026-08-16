import re
import streamlit as st
from utils.ui import page_header, back_to_features
from utils.pdf import clip_text
from utils.ai import ask_llm

page_header("🛠️", "Technology Detection", "Identify models, frameworks, algorithms, libraries and technologies.")
back_to_features()

if not st.session_state.paper_text:
    st.warning("Upload a paper from Features first."); st.stop()

if st.button("🛠️ Detect Technologies", use_container_width=True):
    result = ask_llm(f"""Extract technologies from this paper. Group them as:
Models, Algorithms, Frameworks, Libraries, Programming Languages, Tools and Datasets.
Do not invent technologies.

PAPER:
{clip_text(st.session_state.paper_text, 14000)}""", 1200)

    if result:
        st.markdown(f'<div class="result-card">{result}</div>', unsafe_allow_html=True)
    else:
        known = ["Python","Java","C++","TensorFlow","PyTorch","Keras","OpenCV","CNN","ResNet","YOLO","Random Forest","SVM","BERT","Transformer","FastAPI","Flask"]
        found = [x for x in known if re.search(r"\b"+re.escape(x)+r"\b", st.session_state.paper_text, re.I)]
        st.markdown(f'<div class="result-card"><b>Local detection:</b><br>{", ".join(found) if found else "No common technology names detected."}</div>', unsafe_allow_html=True)
