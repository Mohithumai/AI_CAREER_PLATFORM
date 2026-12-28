import streamlit as st
import streamlit.components.v1 as components


def show_home(switch_page_callback):
    st.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    :root {
        --bg: #0B0C10;
        --card: rgba(20, 23, 32, 0.78);
        --card-hover: rgba(26, 30, 42, 0.94);
        --line: rgba(244, 241, 234, 0.08);
        --line-hi: rgba(255, 107, 74, 0.42);
        --coral: #FF6B4A;
        --indigo: #6C8CFF;
        --text: #F4F1EA;
        --muted: #98A0B3;
    }

    html, body, .stApp, .main, [data-testid="stAppViewContainer"], [data-testid="stHeader"], .block-container {
        background: transparent !important;
    }
    [data-testid="stAppViewContainer"] {
        background-color: #0B0C10 !important;
    }
    #MainMenu, footer, .stDeployButton { display: none !important; }
    [data-testid="stToolbar"] { visibility: hidden !important; }

    .block-container {
        padding-top: 2.2rem !important;
        padding-bottom: 3rem !important;
        max-width: 1080px !important;
        position: relative;
        z-index: 2;
    }

    p, div, span, label, li {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: var(--text);
    }
    h1, h2, h3, h4 {
        font-family: 'Space Grotesk', sans-serif !important;
        letter-spacing: -0.03em !important;
        color: var(--text);
    }

    /* Subtle ambient background frame */
    [data-testid="stIFrame"],
    [data-testid="stIFrame"] > iframe,
    div[data-testid="stIFrame"] iframe {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        min-height: 100vh !important;
        max-width: 100vw !important;
        z-index: 0 !important;
        pointer-events: none !important;
        border: none !important;
        background: transparent !important;
    }

    .hero-box {
        background: linear-gradient(145deg, rgba(20, 23, 32, 0.88), rgba(14, 16, 23, 0.82));
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid var(--line);
        border-radius: 22px;
        padding: 42px 38px;
        margin-bottom: 24px;
        position: relative;
        overflow: hidden;
    }
    .hero-box::before {
        content: "";
        position: absolute;
        top: -100px;
        right: -100px;
        width: 280px;
        height: 280px;
        background: radial-gradient(circle, rgba(255, 107, 74, 0.14), transparent 70%);
        pointer-events: none;
    }
    .badge-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 6px 14px;
        border-radius: 999px;
        background: rgba(255, 107, 74, 0.12);
        border: 1px solid rgba(255, 107, 74, 0.32);
        color: #FF8A70 !important;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-bottom: 18px;
    }
    .hero-title {
        font-size: clamp(2.2rem, 4.4vw, 3.5rem);
        line-height: 1.08;
        font-weight: 700;
        margin: 0 0 14px 0;
    }
    .hero-title span.grad {
        background: linear-gradient(90deg, #FF6B4A 0%, #FFB067 52%, #6C8CFF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-sub {
        color: var(--muted) !important;
        font-size: 15.5px;
        line-height: 1.65;
        max-width: 640px;
        margin: 0;
    }

    .bento-card {
        background: var(--card);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid var(--line);
        border-radius: 18px;
        padding: 24px;
        height: 100%;
        transition: transform 0.25s ease, border-color 0.25s ease, background 0.25s ease;
    }
    .bento-card:hover {
        transform: translateY(-3px);
        border-color: var(--line-hi);
        background: var(--card-hover);
    }
    .bento-tag {
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--indigo) !important;
        margin-bottom: 10px;
        display: block;
    }
    .bento-card h3 {
        font-size: 1.2rem;
        margin: 0 0 8px 0;
    }
    .bento-card p {
        color: var(--muted) !important;
        font-size: 13.5px;
        line-height: 1.6;
        margin: 0;
    }

    .launch-wrap .stButton > button {
        background: linear-gradient(135deg, #FF6B4A 0%, #FF8E53 100%) !important;
        color: #0B0C10 !important;
        border: none !important;
        border-radius: 12px !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 700 !important;
        font-size: 14px !important;
        letter-spacing: 0.04em !important;
        text-transform: uppercase !important;
        height: 50px !important;
        padding: 0 28px !important;
        box-shadow: 0 10px 28px rgba(255, 107, 74, 0.26) !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
    }
    .launch-wrap .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 14px 34px rgba(255, 107, 74, 0.38) !important;
        color: #0B0C10 !important;
    }
    </style>
    """)

    # Subtle architectural dot-grid + slow breathing ambient glow
    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="UTF-8">
      <style>
        html, body {
          margin: 0;
          padding: 0;
          width: 100vw;
          height: 100vh;
          background-color: #0B0C10;
          background-image: radial-gradient(rgba(244, 241, 234, 0.09) 1px, transparent 1px);
          background-size: 28px 28px;
          overflow: hidden;
          position: relative;
        }
        .vignette {
          position: absolute;
          inset: 0;
          background: radial-gradient(circle at 50% 35%, transparent 25%, #0B0C10 92%);
          pointer-events: none;
        }
        .glow-a {
          position: absolute;
          width: 520px;
          height: 520px;
          top: -140px;
          left: 12%;
          border-radius: 50%;
          background: radial-gradient(circle, rgba(255, 107, 74, 0.09), transparent 70%);
          animation: driftA 14s ease-in-out infinite alternate;
          pointer-events: none;
        }
        .glow-b {
          position: absolute;
          width: 560px;
          height: 560px;
          bottom: -180px;
          right: 10%;
          border-radius: 50%;
          background: radial-gradient(circle, rgba(108, 140, 255, 0.09), transparent 70%);
          animation: driftB 16s ease-in-out infinite alternate;
          pointer-events: none;
        }
        @keyframes driftA {
          0% { transform: translate(0px, 0px) scale(1); }
          100% { transform: translate(45px, 28px) scale(1.08); }
        }
        @keyframes driftB {
          0% { transform: translate(0px, 0px) scale(1); }
          100% { transform: translate(-40px, -25px) scale(1.06); }
        }
      </style>
    </head>
    <body>
      <div class="glow-a"></div>
      <div class="glow-b"></div>
      <div class="vignette"></div>
    </body>
    </html>
    """, height=1)

    st.html("""
    <div class="hero-box">
        <div class="badge-pill">Resume &amp; Interview Studio</div>
        <h1 class="hero-title">Sharper Resumes.<br><span class="grad">Smarter Role Prep.</span></h1>
        <p class="hero-sub">
            Benchmark your PDF resume against job descriptions, uncover missing technical skills,
            rewrite weak bullet points with impact metrics, and practice role-tailored interview questions.
        </p>
    </div>
    """)

    st.markdown('<div class="launch-wrap">', unsafe_allow_html=True)
    if st.button("Open Resume Analyzer →"):
        switch_page_callback("analyzer")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.html("""
        <div class="bento-card">
            <span class="bento-tag">01 · Skill &amp; JD Fit</span>
            <h3>ATS &amp; Gap Radar</h3>
            <p>Extract resume text cleanly, visualize category balance, simulate skill additions, and spot missing job keywords.</p>
        </div>
        """)
    with c2:
        st.html("""
        <div class="bento-card">
            <span class="bento-tag">02 · Content Polish</span>
            <h3>Impact Rewriter</h3>
            <p>Turn passive lines into quantified, action-driven statements and compare original vs. rewritten drafts side by side.</p>
        </div>
        """)
    with c3:
        st.html("""
        <div class="bento-card">
            <span class="bento-tag">03 · Mock Practice</span>
            <h3>Voice Interview Lab</h3>
            <p>Generate targeted questions from your stack, answer by voice, get structured feedback, and tackle follow-ups.</p>
        </div>
        """)
