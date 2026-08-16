import streamlit as st

from utils.ui import setup_page, top_navigation
from utils.pdf import extract_pdf


# ============================================================
# INITIALIZE SESSION STATE
# ============================================================

if "paper_text" not in st.session_state:
    st.session_state.paper_text = ""

if "paper_name" not in st.session_state:
    st.session_state.paper_name = ""

if "paper_pages" not in st.session_state:
    st.session_state.paper_pages = 0

if "paper_words" not in st.session_state:
    st.session_state.paper_words = 0

if "second_paper_text" not in st.session_state:
    st.session_state.second_paper_text = ""

if "second_paper_name" not in st.session_state:
    st.session_state.second_paper_name = ""


# ============================================================
# PAGE SETUP
# ============================================================

setup_page()
top_navigation()


# ============================================================
# PAGE HEADER
# ============================================================

st.html(
    """
    <div class="page-header">

        <div class="page-icon">
            ✨
        </div>

        <div class="page-title">
            Research Features
        </div>

        <div class="page-subtitle">
            Upload your research paper first, then choose any research tool.
        </div>

    </div>
    """
)


# ============================================================
# UPLOAD SECTION
# ============================================================

st.html(
    """
    <div class="section-card">

        <div class="page-icon">
            📤
        </div>

        <h2>
            Upload Research Paper
        </h2>

        <p>
            Upload one PDF here. The same paper will be available to all tools.
        </p>

    </div>
    """
)


# ============================================================
# PDF UPLOAD
# ============================================================

uploaded_file = st.file_uploader(
    "Upload your research paper",
    type=["pdf"],
    key="main_research_paper"
)


# ============================================================
# PROCESS PDF
# ============================================================

if uploaded_file is not None:

    # Only process when a new paper is uploaded
    if st.session_state.paper_name != uploaded_file.name:

        try:

            paper_text, page_count = extract_pdf(
                uploaded_file
            )

            if paper_text:

                st.session_state.paper_text = paper_text

                st.session_state.paper_name = (
                    uploaded_file.name
                )

                st.session_state.paper_pages = (
                    page_count
                    if page_count
                    else 0
                )

                st.session_state.paper_words = len(
                    paper_text.split()
                )

                st.success(
                    f"✅ Paper loaded successfully: "
                    f"{uploaded_file.name}"
                )

            else:

                st.error(
                    "Could not extract text from this PDF."
                )

        except Exception as e:

            st.error(
                f"Error reading PDF: {e}"
            )


# ============================================================
# PAPER STATUS
# ============================================================

if st.session_state.paper_text:

    st.success(
        f"📄 Current Paper: "
        f"{st.session_state.paper_name}"
    )

    info1, info2, info3 = st.columns(3)

    with info1:

        st.metric(
            "Pages",
            st.session_state.paper_pages
        )

    with info2:

        st.metric(
            "Words",
            f"{st.session_state.paper_words:,}"
        )

    with info3:

        st.metric(
            "Status",
            "Ready"
        )

else:

    st.warning(
        "Upload a PDF above to unlock the research tools."
    )


# ============================================================
# RESEARCH TOOLS TITLE
# ============================================================

st.html(
    """
    <div style="
        margin-top: 35px;
        margin-bottom: 20px;
    ">

        <h2>
            🧰 Research Tools
        </h2>

        <p>
            Choose a tool below to analyze and understand your research paper.
        </p>

    </div>
    """
)


# ============================================================
# TOOL CARD
# ============================================================

def show_tool(
    icon,
    title,
    description,
    page_name,
    button_text
):

    st.html(
        f"""
        <div class="tool-card">

            <div class="tool-icon">
                {icon}
            </div>

            <h3>
                {title}
            </h3>

            <p>
                {description}
            </p>

        </div>
        """
    )

    if st.button(
        button_text,
        key=f"open_{page_name}",
        use_container_width=True
    ):

        if not st.session_state.paper_text:

            st.warning(
                "Please upload a research paper first."
            )

        else:

            st.switch_page(
                f"pages/{page_name}.py"
            )


# ============================================================
# TOOL ROW 1
# ============================================================

col1, col2, col3 = st.columns(
    3,
    gap="large"
)


with col1:

    show_tool(
        "📄",
        "Paper Analysis",
        "Understand the structure, methodology, problem and contribution of your research paper.",
        "paper_analysis",
        "📄 Open Paper Analysis"
    )


with col2:

    show_tool(
        "💬",
        "Paper Q&A",
        "Ask questions about your research paper and receive AI-powered answers.",
        "paper_qa",
        "💬 Open Paper Q&A"
    )


with col3:

    show_tool(
        "📜",
        "AI Summary",
        "Turn a lengthy research paper into a concise and useful summary.",
        "summary",
        "📜 Generate AI Summary"
    )


# ============================================================
# TOOL ROW 2
# ============================================================

col1, col2, col3 = st.columns(
    3,
    gap="large"
)


with col1:

    show_tool(
        "🛠️",
        "Technology Detection",
        "Identify models, frameworks, algorithms and technologies used in the paper.",
        "technology",
        "🛠️ Detect Technologies"
    )


with col2:

    show_tool(
        "⚖️",
        "Compare Papers",
        "Compare two research papers and identify similarities and differences.",
        "compare",
        "⚖️ Compare Papers"
    )


with col3:

    show_tool(
        "🔬",
        "Research Gap",
        "Discover limitations, missing areas and possible research opportunities.",
        "research_gap",
        "🔬 Find Research Gap"
    )


# ============================================================
# TOOL ROW 3
# ============================================================

col1, col2, col3 = st.columns(
    3,
    gap="large"
)


with col1:

    show_tool(
        "💡",
        "Research Ideas",
        "Generate possible future research directions and ideas based on the paper.",
        "research_ideas",
        "💡 Generate Ideas"
    )


with col2:

    st.html(
        """
        <div class="tool-card">

            <div class="tool-icon">
                📊
            </div>

            <h3>
                Research Dashboard
            </h3>

            <p>
                View an overview of your research paper,
                extracted information and research insights.
            </p>

        </div>
        """
    )

    if st.button(
        "📊 Open Dashboard",
        key="open_dashboard",
        use_container_width=True
    ):

        st.switch_page(
            "pages/dashboard.py"
        )


with col3:

    st.html(
        """
        <div class="tool-card">

            <div class="tool-icon">
                🧠
            </div>

            <h3>
                Research Workspace
            </h3>

            <p>
                Use the complete ResearchMind AI workspace
                to understand, analyze and explore your paper.
            </p>

        </div>
        """
    )

    if st.button(
        "🧠 Open Workspace",
        key="open_workspace",
        use_container_width=True
    ):

        if st.session_state.paper_text:

            st.switch_page(
                "pages/dashboard.py"
            )

        else:

            st.warning(
                "Please upload a research paper first."
            )


# ============================================================
# CURRENT PAPER INFORMATION
# ============================================================

if st.session_state.paper_text:

    st.html(
        """
        <div class="section-card">

            <h2>
                📚 Current Research Paper
            </h2>

            <p>
                Your uploaded paper is available across
                the ResearchMind AI tools.
            </p>

        </div>
        """
    )

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Paper",
            st.session_state.paper_name
        )

    with c2:

        st.metric(
            "Pages",
            st.session_state.paper_pages
        )

    with c3:

        st.metric(
            "Words",
            f"{st.session_state.paper_words:,}"
        )


# ============================================================
# FOOTER
# ============================================================

st.html(
    """
    <div class="footer">

        <strong>
            ResearchMind AI
        </strong>

        <br><br>

        AI-powered research paper intelligence
        for understanding, analyzing and discovering
        insights from academic papers.

    </div>
    """
)