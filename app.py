import streamlit as st
import time
from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ═══════════════════════════════════════════
   RESET & BASE
═══════════════════════════════════════════ */
*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: #e8e4dc;
}

.stApp {
    background: #0a0a0f;
    background-image:
        radial-gradient(ellipse 80% 50% at 20% -10%, rgba(255,140,50,0.12) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 110%, rgba(255,80,30,0.08) 0%, transparent 55%);
}

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 4rem; max-width: 1200px; }

/* ═══════════════════════════════════════════
   GLOBAL STREAMLIT TEXT OVERRIDES
   (Fixes black text on dark background)
═══════════════════════════════════════════ */

/* All markdown containers */
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] div,
[data-testid="stMarkdownContainer"] strong,
[data-testid="stMarkdownContainer"] em,
[data-testid="stMarkdownContainer"] code,
[data-testid="stMarkdownContainer"] blockquote {
    color: #e8e4dc !important;
}

[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4,
[data-testid="stMarkdownContainer"] h5 {
    color: #f0ebe0 !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
}

/* Expanders */
[data-testid="stExpander"],
[data-testid="stExpander"] *,
details summary,
details summary * {
    color: #a09890 !important;
}

[data-testid="stExpander"] [data-testid="stMarkdownContainer"] *,
[data-testid="stExpander"] p,
[data-testid="stExpander"] li,
[data-testid="stExpander"] span {
    color: #cdc8bf !important;
}

/* Warning / info / error boxes */
[data-testid="stAlert"] {
    background: rgba(255,140,50,0.1) !important;
    border: 1px solid rgba(255,140,50,0.3) !important;
    border-radius: 10px !important;
}
[data-testid="stAlert"] * { color: #f0ebe0 !important; }

/* Spinner text */
.stSpinner > div { color: #ff8c32 !important; }
[data-testid="stSpinner"] * { color: #ff8c32 !important; }

/* General paragraph / text */
p, span, li, div {
    color: #e8e4dc;
}

/* ═══════════════════════════════════════════
   HERO HEADER
═══════════════════════════════════════════ */
.hero {
    text-align: center;
    padding: 3.5rem 0 2.5rem;
    position: relative;
}
.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #ff8c32;
    margin-bottom: 1rem;
    opacity: 0.9;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 6vw, 5rem);
    font-weight: 800;
    line-height: 1.0;
    letter-spacing: -0.03em;
    color: #f0ebe0;
    margin: 0 0 1rem;
}
.hero h1 span { color: #ff8c32; }
.hero-sub {
    font-size: 1.05rem;
    font-weight: 300;
    color: #a09890;
    max-width: 520px;
    margin: 0 auto;
    line-height: 1.65;
}

/* Divider */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,140,50,0.3), transparent);
    margin: 2rem 0;
}

/* ═══════════════════════════════════════════
   INPUT CARD
═══════════════════════════════════════════ */
.input-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,140,50,0.15);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    backdrop-filter: blur(8px);
}

/* Input field — light text on dark background (FIXED: was black) */
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(255,140,50,0.25) !important;
    border-radius: 10px !important;
    color: #000000 !important;   /* 👈 BLACK TEXT */
    caret-color: #000000 !important; /* 👈 BLACK CURSOR */
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextInput > div > div > input::placeholder {
    color: rgba(0, 0, 0, 0.4) !important;
}
.stTextInput > div > div > input:focus {
    border-color: #ff8c32 !important;
    box-shadow: 0 0 0 3px rgba(255,140,50,0.12) !important;
    outline: none !important;
}
.stTextInput > label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: #ff8c32 !important;
    font-weight: 500 !important;
}

/* ═══════════════════════════════════════════
   PRIMARY BUTTON
═══════════════════════════════════════════ */
.stButton > button {
    background: linear-gradient(135deg, #ff8c32 0%, #ff5a1a 100%) !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.7rem 2.2rem !important;
    cursor: pointer !important;
    transition: transform 0.15s, box-shadow 0.15s, opacity 0.15s !important;
    box-shadow: 0 4px 20px rgba(255,140,50,0.3) !important;
    width: 100%;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(255,140,50,0.4) !important;
    opacity: 0.95 !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ═══════════════════════════════════════════
   DOWNLOAD BUTTON
═══════════════════════════════════════════ */
[data-testid="stDownloadButton"] button {
    background: rgba(255,140,50,0.1) !important;
    color: #ff8c32 !important;
    border: 1px solid rgba(255,140,50,0.35) !important;
    border-radius: 8px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.08em !important;
    transition: background 0.2s !important;
    margin-top: 1rem;
}
[data-testid="stDownloadButton"] button:hover {
    background: rgba(255,140,50,0.2) !important;
}

/* ═══════════════════════════════════════════
   PIPELINE STEP CARDS
═══════════════════════════════════════════ */
.step-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 1.2rem;
    position: relative;
    overflow: hidden;
    transition: border-color 0.3s, background 0.3s;
}
.step-card.active {
    border-color: rgba(255,140,50,0.4);
    background: rgba(255,140,50,0.04);
}
.step-card.done {
    border-color: rgba(80,200,120,0.3);
    background: rgba(80,200,120,0.03);
}
.step-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    border-radius: 14px 0 0 14px;
    background: rgba(255,255,255,0.05);
    transition: background 0.3s;
}
.step-card.active::before { background: #ff8c32; }
.step-card.done::before   { background: #50c878; }

.step-header {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    margin-bottom: 0.3rem;
}
.step-num {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 0.15em;
    color: #ff8c32;
    opacity: 0.7;
}
.step-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: #f0ebe0;
}
.step-status { margin-left: auto; font-family: 'DM Mono', monospace; font-size: 0.68rem; letter-spacing: 0.1em; }
.status-waiting { color: #555; }
.status-running { color: #ff8c32; }
.status-done    { color: #50c878; }
.step-desc { font-size: 0.82rem; color: #706860; margin-top: 0.3rem; }

/* ═══════════════════════════════════════════
   RAW RESULT PANELS (inside expanders)
═══════════════════════════════════════════ */
.result-panel {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1.8rem 2rem;
    margin-top: 0.5rem;
}
.result-panel-title {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #ff8c32;
    margin-bottom: 1rem;
    padding-bottom: 0.7rem;
    border-bottom: 1px solid rgba(255,140,50,0.15);
}
.result-content {
    font-size: 0.9rem;
    line-height: 1.8;
    color: #cdc8bf !important;
    white-space: pre-wrap;
    font-family: 'DM Sans', sans-serif;
}

/* ═══════════════════════════════════════════
   SECTION HEADING
═══════════════════════════════════════════ */
.section-heading {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #f0ebe0;
    margin: 2rem 0 1rem;
}

/* ═══════════════════════════════════════════
   REPORT & FEEDBACK PANELS
   (FIXED: no more HTML div wrapping trick)
═══════════════════════════════════════════ */
.report-box {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 140, 50, 0.25);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-top: 0.5rem;
    margin-bottom: 1.5rem;
}
.feedback-box {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(80, 200, 120, 0.25);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-top: 0.5rem;
}

.box-title {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    padding-bottom: 0.8rem;
    margin-bottom: 1.2rem;
}
.box-title.orange {
    color: #ff8c32;
    border-bottom: 1px solid rgba(255, 140, 50, 0.2);
}
.box-title.green {
    color: #50c878;
    border-bottom: 1px solid rgba(80, 200, 120, 0.15);
}

/* Text inside report/feedback boxes (rendered by Streamlit markdown) */
.report-box [data-testid="stMarkdownContainer"] *,
.feedback-box [data-testid="stMarkdownContainer"] * {
    color: #f0ebe0 !important;
}
.report-box [data-testid="stMarkdownContainer"] h1,
.report-box [data-testid="stMarkdownContainer"] h2,
.report-box [data-testid="stMarkdownContainer"] h3,
.feedback-box [data-testid="stMarkdownContainer"] h1,
.feedback-box [data-testid="stMarkdownContainer"] h2,
.feedback-box [data-testid="stMarkdownContainer"] h3 {
    color: #ffffff !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    margin-top: 1.4rem !important;
}
.report-box [data-testid="stMarkdownContainer"] p,
.feedback-box [data-testid="stMarkdownContainer"] p {
    color: #ddd8cf !important;
    font-size: 0.97rem !important;
    line-height: 1.85 !important;
}
.report-box [data-testid="stMarkdownContainer"] li,
.feedback-box [data-testid="stMarkdownContainer"] li {
    color: #cdc8bf !important;
    font-size: 0.93rem !important;
    line-height: 1.75 !important;
}
.report-box [data-testid="stMarkdownContainer"] strong,
.feedback-box [data-testid="stMarkdownContainer"] strong {
    color: #ffffff !important;
    font-weight: 600 !important;
}
.report-box [data-testid="stMarkdownContainer"] code,
.feedback-box [data-testid="stMarkdownContainer"] code {
    background: rgba(255,140,50,0.12) !important;
    color: #ff8c32 !important;
    padding: 0.1em 0.4em;
    border-radius: 4px;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85em !important;
}
.report-box [data-testid="stMarkdownContainer"] blockquote,
.feedback-box [data-testid="stMarkdownContainer"] blockquote {
    border-left: 3px solid rgba(255,140,50,0.4) !important;
    padding-left: 1rem !important;
    color: #a09890 !important;
}

/* ═══════════════════════════════════════════
   FOOTER NOTICE
═══════════════════════════════════════════ */
.notice {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: #3a3530;
    text-align: center;
    margin-top: 3rem;
    letter-spacing: 0.08em;
}
</style>
""", unsafe_allow_html=True)


# ── Helper: render a step card ────────────────────────────────────────────────
def step_card(num: str, title: str, state: str, desc: str = ""):
    status_map = {
        "waiting": ("WAITING",   "status-waiting"),
        "running": ("● RUNNING", "status-running"),
        "done":    ("✓ DONE",    "status-done"),
    }
    label, cls = status_map.get(state, ("", ""))
    card_cls = {"running": "active", "done": "done"}.get(state, "")
    desc_html = f'<div class="step-desc">{desc}</div>' if desc else ""
    st.markdown(f"""
    <div class="step-card {card_cls}">
        <div class="step-header">
            <span class="step-num">{num}</span>
            <span class="step-title">{title}</span>
            <span class="step-status {cls}">{label}</span>
        </div>
        {desc_html}
    </div>
    """, unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
for key in ("results", "running", "done"):
    if key not in st.session_state:
        st.session_state[key] = {} if key == "results" else False


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">Multi-Agent AI System</div>
    <h1>Deep<span>Research</span></h1>
    <p class="hero-sub">
        Four specialized AI agents collaborate — searching, scraping, writing,
        and critiquing — to deliver a polished research report on any topic.
    </p>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ── Layout: input left, pipeline right ───────────────────────────────────────
col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

with col_input:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Quantum computing breakthroughs in 2025",
        key="topic_input",
        label_visibility="visible",
    )
    run_btn = st.button("⚡  Run Research Pipeline", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Example chips
    st.markdown("""
    <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-bottom:1.5rem;align-items:center;">
        <span style="font-family:'DM Mono',monospace;font-size:0.68rem;color:#605850;letter-spacing:0.1em;">TRY →</span>
        <span style="background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);border-radius:6px;padding:0.25rem 0.7rem;font-size:0.75rem;color:#a09890;font-family:'DM Sans',sans-serif;">LLM agents 2025</span>
        <span style="background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);border-radius:6px;padding:0.25rem 0.7rem;font-size:0.75rem;color:#a09890;font-family:'DM Sans',sans-serif;">CRISPR gene editing</span>
        <span style="background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);border-radius:6px;padding:0.25rem 0.7rem;font-size:0.75rem;color:#a09890;font-family:'DM Sans',sans-serif;">Fusion energy progress</span>
    </div>
    """, unsafe_allow_html=True)

with col_pipeline:
    st.markdown('<div class="section-heading">Pipeline</div>', unsafe_allow_html=True)

    r = st.session_state.results

    def s(step):
        steps = ["search", "reader", "writer", "critic"]
        if not r and not st.session_state.running:
            return "waiting"
        if step in r:
            return "done"
        if st.session_state.running:
            for k in steps:
                if k not in r:
                    return "running" if k == step else "waiting"
        return "waiting"

    step_card("01", "Search Agent",  s("search"), "Gathers recent web information")
    step_card("02", "Reader Agent",  s("reader"), "Scrapes & extracts deep content")
    step_card("03", "Writer Chain",  s("writer"), "Drafts the full research report")
    step_card("04", "Critic Chain",  s("critic"), "Reviews & scores the report")


# ── Trigger pipeline ──────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done = False
        st.rerun()

# ── Run pipeline ──────────────────────────────────────────────────────────────
if st.session_state.running and not st.session_state.done:
    results = {}
    topic_val = st.session_state.topic_input

    # Step 1 — Search
    with st.spinner("🔍  Search Agent is working…"):
        search_agent = build_search_agent()
        sr = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic_val}")]
        })
        results["search"] = sr["messages"][-1].content
        st.session_state.results = dict(results)

    # Step 2 — Reader
    with st.spinner("📄  Reader Agent is scraping top resources…"):
        reader_agent = build_reader_agent()
        rr = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic_val}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{results['search'][:800]}"
            )]
        })
        results["reader"] = rr["messages"][-1].content
        st.session_state.results = dict(results)

    # Step 3 — Writer
    with st.spinner("✍️  Writer is drafting the report…"):
        research_combined = (
            f"SEARCH RESULTS:\n{results['search']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
        )
        results["writer"] = writer_chain.invoke({
            "topic": topic_val,
            "research": research_combined
        })
        st.session_state.results = dict(results)

    # Step 4 — Critic
    with st.spinner("🧐  Critic is reviewing the report…"):
        results["critic"] = critic_chain.invoke({
            "report": results["writer"]
        })
        st.session_state.results = dict(results)

    st.session_state.running = False
    st.session_state.done = True
    st.rerun()


# ── Results display ───────────────────────────────────────────────────────────
r = st.session_state.results

if r:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Results</div>', unsafe_allow_html=True)

    # ── Raw expanders ──
    if "search" in r:
        with st.expander("🔍 Search Results (raw)", expanded=False):
            st.markdown(
                f'<div class="result-panel">'
                f'<div class="result-panel-title">Search Agent Output</div>'
                f'<div class="result-content">{r["search"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    if "reader" in r:
        with st.expander("📄 Scraped Content (raw)", expanded=False):
            st.markdown(
                f'<div class="result-panel">'
                f'<div class="result-panel-title">Reader Agent Output</div>'
                f'<div class="result-content">{r["reader"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    # ── Final Report ──────────────────────────────────────────────────────────
    # NOTE: We use st.container() + CSS class on a wrapper div.
    # The Streamlit markdown call is OUTSIDE the HTML div to avoid overlap.
    if "writer" in r:
        st.markdown(
            '<div class="box-title orange" style="margin-top:1.5rem;">📝 Final Research Report</div>',
            unsafe_allow_html=True,
        )
        # Wrap with a container that has the styled border/bg
        with st.container():
            st.markdown('<div class="report-box">', unsafe_allow_html=True)
            st.markdown(r["writer"])   # Streamlit renders markdown natively here
            st.markdown('</div>', unsafe_allow_html=True)

        st.download_button(
            label="⬇  Download Report (.md)",
            data=r["writer"],
            file_name=f"research_report_{int(time.time())}.md",
            mime="text/markdown",
        )

    # ── Critic Feedback ───────────────────────────────────────────────────────
    if "critic" in r:
        st.markdown(
            '<div class="box-title green" style="margin-top:2rem;">🧐 Critic Feedback</div>',
            unsafe_allow_html=True,
        )
        with st.container():
            st.markdown('<div class="feedback-box">', unsafe_allow_html=True)
            st.markdown(r["critic"])
            st.markdown('</div>', unsafe_allow_html=True)


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(
    '<div class="notice">ResearchMind · Powered by LangChain multi-agent pipeline · Built with Streamlit</div>',
    unsafe_allow_html=True,
)