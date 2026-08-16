import streamlit as st
from utils.ui import page_header

page_header("📊", "Research Dashboard", "Your central workspace for research paper intelligence.")

if st.session_state.get("paper_text", ""):
    st.success(f"Current paper: {st.session_state.paper_name}")
    c1, c2, c3 = st.columns(3)
    c1.metric("Pages", st.session_state.paper_pages)
    c2.metric("Words", f"{st.session_state.paper_words:,}")
    c3.metric("Status", "Ready")
    st.markdown("""
    <div class="section-card">
        <h2>🧰 Available Tools</h2>
        <p>📄 Paper Analysis · 💬 Q&A · 🛠️ Technology Detection · 📜 Summary · 💡 Research Ideas · ⚖️ Compare · 🔬 Research Gap</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.info("No paper is loaded yet.")
    if st.button("✨ Go to Features", use_container_width=True):
        st.switch_page("pages/features.py")
