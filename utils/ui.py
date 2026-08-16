import streamlit as st


# ============================================================
# PAGE SETUP / GLOBAL UI
# ============================================================

def setup_page():
    dark = st.session_state.get("dark_mode", False)

    if dark:
        background = """
        background:
        radial-gradient(circle at 10% 5%, rgba(168,85,247,.38), transparent 28%),
        radial-gradient(circle at 90% 10%, rgba(126,34,206,.30), transparent 30%),
        radial-gradient(circle at 50% 95%, rgba(91,33,182,.22), transparent 35%),
        linear-gradient(135deg, #05030d 0%, #0d0719 50%, #080512 100%);
        """

        surface = "rgba(15,10,30,.92)"
        text = "#f5f3ff"
        muted = "#cbc3dc"
        border = "rgba(168,85,247,.28)"
        nav = "rgba(7,5,16,.97)"
        input_bg = "#11101d"

    else:
        background = """
        background:
        radial-gradient(circle at 10% 8%, rgba(139,92,246,.20), transparent 28%),
        radial-gradient(circle at 90% 12%, rgba(168,85,247,.16), transparent 30%),
        radial-gradient(circle at 50% 92%, rgba(124,58,237,.10), transparent 36%),
        linear-gradient(135deg, #faf9ff 0%, #f4f0ff 48%, #f8fbff 100%);
        """

        surface = "rgba(255,255,255,.94)"
        text = "#17245b"
        muted = "#52617f"
        border = "rgba(124,58,237,.16)"
        nav = "rgba(255,255,255,.98)"
        input_bg = "#ffffff"

    st.markdown(
        f"""
<style>

/* ============================================================
   GLOBAL APP
   ============================================================ */

.stApp {{
    {background}
    background-attachment: fixed;
    color: {text};
}}

.block-container {{
    max-width: 1180px;
    padding-top: 96px !important;
    padding-bottom: 60px !important;
}}

header[data-testid="stHeader"] {{
    background: transparent !important;
}}


/* ============================================================
   FIXED TOP NAVIGATION
   ============================================================ */

.rm-topbar {{
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    height: 70px;
    z-index: 999999;

    display: flex;
    align-items: center;

    gap: 10px;
    padding: 0 28px;

    background: {nav};

    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);

    border-bottom: 1px solid {border};

    box-shadow: 0 5px 28px rgba(50,30,100,.12);
}}

.rm-logo {{
    color: {text} !important;

    font-size: 21px;
    font-weight: 850;

    white-space: nowrap;

    margin-right: 18px;

    text-decoration: none !important;
}}

.rm-nav {{
    display: flex;
    align-items: center;

    gap: 6px;
}}

.rm-nav a {{
    color: {text} !important;

    text-decoration: none !important;

    font-size: 16px;
    font-weight: 750;

    padding: 10px 15px;

    border-radius: 12px;

    transition: .18s ease;

    white-space: nowrap;
}}

.rm-nav a:hover {{
    background: rgba(124,58,237,.13);

    color: #7c3aed !important;

    transform: translateY(-1px);
}}


/* ============================================================
   BUTTONS
   ============================================================ */

.stButton > button {{
    border-radius: 13px !important;

    min-height: 44px !important;

    font-weight: 700 !important;

    border: 1px solid rgba(124,58,237,.32) !important;

    background: {surface} !important;

    color: {text} !important;

    box-shadow: 0 5px 18px rgba(70,40,140,.07) !important;
}}

.stButton > button:hover {{
    border-color: #7c3aed !important;

    color: #7c3aed !important;
}}

.stButton > button[kind="primary"] {{
    background: linear-gradient(
        90deg,
        #7c3aed,
        #9333ea
    ) !important;

    color: white !important;

    border: none !important;
}}


/* ============================================================
   THEME BUTTON
   ============================================================ */

.rm-theme-wrap {{
    display: flex;

    justify-content: flex-end;

    margin: 4px 0 18px;
}}


/* ============================================================
   FILE UPLOADER
   ============================================================ */

[data-testid="stFileUploader"] section {{
    background: {surface} !important;

    border: 2px dashed rgba(124,58,237,.55) !important;

    border-radius: 18px !important;

    padding: 16px !important;
}}

[data-testid="stFileUploaderDropzone"] {{
    background: {surface} !important;
}}

[data-testid="stFileUploaderDropzone"] button {{
    background: {surface} !important;

    color: {text} !important;

    border: 1px solid rgba(124,58,237,.35) !important;
}}

[data-testid="stFileUploaderDropzone"] button:hover {{
    border-color: #7c3aed !important;

    color: #7c3aed !important;
}}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] small {{
    color: {muted} !important;
}}


/* ============================================================
   CARDS
   ============================================================ */

.hero,
.page-header,
.section-card,
.mini-card,
.tool-card,
.result-card,
.compare-box {{
    background: {surface};

    border: 1px solid {border};

    box-shadow: 0 14px 42px rgba(70,40,140,.08);
}}


/* ============================================================
   HERO
   ============================================================ */

.hero {{
    border-radius: 28px;

    padding: 52px 58px;

    margin-bottom: 24px;
}}

.eyebrow {{
    color: #7c3aed;

    font-size: 14px;

    font-weight: 800;

    letter-spacing: 2px;

    margin-bottom: 10px;
}}

.hero h1 {{
    background: linear-gradient(
        90deg,
        #5b21b6 0%,
        #7c3aed 45%,
        #c026d3 100%
    );

    -webkit-background-clip: text;
    background-clip: text;

    -webkit-text-fill-color: transparent;

    color: transparent;

    font-size: 58px;

    margin: 0 0 18px;

    font-weight: 850;

    letter-spacing: -1.5px;
}}

.hero p {{
    color: {muted};

    font-size: 21px;

    line-height: 1.7;

    max-width: 920px;
}}


/* ============================================================
   PAGE HEADER
   ============================================================ */

.page-header {{
    border-radius: 26px;

    padding: 40px 46px;

    margin-bottom: 22px;
}}

.page-icon {{
    font-size: 52px;

    margin-bottom: 5px;
}}

.page-title {{
    background: linear-gradient(
        90deg,
        #5b21b6 0%,
        #7c3aed 48%,
        #c026d3 100%
    );

    -webkit-background-clip: text;
    background-clip: text;

    -webkit-text-fill-color: transparent;

    color: transparent;

    font-size: 46px;

    font-weight: 800;

    margin: 5px 0 12px;

    letter-spacing: -0.8px;
}}

.page-subtitle {{
    color: {muted};

    font-size: 19px;

    line-height: 1.6;
}}


/* ============================================================
   SECTION CARDS
   ============================================================ */

.section-card {{
    border-radius: 24px;

    padding: 30px;

    margin: 20px 0;
}}

.section-card h2,
.mini-card h3,
.tool-card h3 {{
    color: {text};
}}

.section-card p,
.mini-card p,
.tool-card p {{
    color: {muted};

    line-height: 1.65;

    font-size: 17px;
}}


/* ============================================================
   MINI CARDS
   ============================================================ */

.mini-card {{
    border-radius: 22px;

    padding: 27px;

    min-height: 190px;

    margin-bottom: 18px;
}}

.mini-icon,
.tool-icon {{
    font-size: 38px;
}}


/* ============================================================
   TOOL CARDS
   ============================================================ */

.tool-card {{
    border-radius: 22px;

    padding: 24px;

    min-height: 190px;

    margin-bottom: 16px;
}}


/* ============================================================
   RESULT CARD
   ============================================================ */

.result-card {{
    border-radius: 22px;

    padding: 28px;

    color: {text};

    line-height: 1.75;

    white-space: pre-wrap;

    margin-top: 18px;
}}


/* ============================================================
   COMPARE BOX
   ============================================================ */

.compare-box {{
    border-radius: 22px;

    padding: 26px;

    min-height: 210px;
}}

.compare-title {{
    color: {text};

    font-size: 21px;

    font-weight: 800;

    margin-bottom: 12px;
}}


/* ============================================================
   FOOTER
   ============================================================ */

.footer {{
    text-align: center;

    color: {muted};

    line-height: 1.6;

    padding: 45px 20px 20px;

    margin-top: 45px;

    border-top: 1px solid {border};
}}


/* ============================================================
   STREAMLIT TEXT INPUTS
   ============================================================ */

.stTextInput input,
.stTextArea textarea {{
    background: {input_bg} !important;

    color: {text} !important;

    border: 1px solid rgba(124,58,237,.30) !important;

    border-radius: 12px !important;
}}

.stTextInput input:focus,
.stTextArea textarea:focus {{
    border-color: #7c3aed !important;

    box-shadow: 0 0 0 1px #7c3aed !important;
}}


/* ============================================================
   SELECTBOX
   ============================================================ */

[data-baseweb="select"] > div {{
    background: {input_bg} !important;

    color: {text} !important;

    border-color: rgba(124,58,237,.30) !important;
}}


/* ============================================================
   ALERT / INFO BOXES
   ============================================================ */

[data-testid="stAlert"] {{
    border-radius: 14px !important;
}}


/* ============================================================
   MOBILE
   ============================================================ */

@media (max-width: 800px) {{

    .rm-topbar {{
        overflow-x: auto;

        height: 64px;

        padding: 8px 10px;
    }}

    .rm-logo {{
        font-size: 17px;

        margin-right: 4px;
    }}

    .rm-nav a {{
        font-size: 14px;

        padding: 8px 10px;
    }}

    .block-container {{
        padding-top: 84px !important;
    }}

    .hero h1 {{
        font-size: 42px;
    }}

    .page-title {{
        font-size: 36px;
    }}

}}

</style>
""",
        unsafe_allow_html=True,
    )


# ============================================================
# TOP NAVIGATION
# ============================================================

def top_navigation():

    nav_html = """
<div class="rm-topbar">

<a class="rm-logo" href="/" target="_self">
📚 ResearchMind AI
</a>

<nav class="rm-nav">

<a href="/" target="_self">
🏠 Home
</a>

<a href="/dashboard" target="_self">
📊 Dashboard
</a>

<a href="/features" target="_self">
✨ Features
</a>

<a href="/about" target="_self">
ℹ️ About
</a>

</nav>

</div>
"""

    st.html(nav_html)

# ============================================================
# PAGE HEADER
# ============================================================

def page_header(icon, title, subtitle):

    setup_page()
    top_navigation()

    header_html = f"""
<div class="page-header">
<div class="page-icon">{icon}</div>
<div class="page-title">{title}</div>
<div class="page-subtitle">{subtitle}</div>
</div>
"""

    # Use st.html instead of st.markdown.
    # This prevents Streamlit from treating the HTML as a code block.
    st.html(header_html)


# ============================================================
# BACK TO FEATURES BUTTON
# ============================================================

def back_to_features():

    if st.button("← Back to Features"):

        try:
            st.switch_page("pages/features.py")
        except Exception:
            st.markdown(
                '<meta http-equiv="refresh" content="0;url=/features">',
                unsafe_allow_html=True,
            )


# ============================================================
# DARK / LIGHT MODE BUTTON
# ============================================================

def theme_button():

    dark = st.session_state.get("dark_mode", False)

    if dark:
        label = "☀️ Light Mode"
    else:
        label = "🌙 Dark Mode"

    if st.button(label, key="home_theme_button"):

        st.session_state["dark_mode"] = not dark

        st.rerun()