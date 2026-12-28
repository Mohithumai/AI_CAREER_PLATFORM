import streamlit as st
import pdfplumber
import time
import json
import streamlit.components.v1 as components
from groq import Groq
import plotly.graph_objects as go

GROQ_MODEL = "openai/gpt-oss-120b"


def show_analyzer(switch_page_callback):
    for _key in [
        "analyzed",
        "resume_text",
        "skills",
        "ats_score",
        "original_bullet",
        "enhanced_bullet",
        "voice_q",
        "voice_transcript",
        "voice_eval",
        "full_rewrite",
        "simulated_skill",
    ]:
        if _key not in st.session_state:
            st.session_state[_key] = False if _key == "analyzed" else None

    st.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    :root {
        --bg: #0C0E14;
        --surface: rgba(20, 23, 32, 0.82);
        --surface-hi: rgba(26, 30, 42, 0.95);
        --border: rgba(244, 241, 234, 0.08);
        --border-hi: rgba(108, 140, 255, 0.42);
        --accent: #FF6B4A;
        --indigo: #6C8CFF;
        --amber: #FBBF24;
        --text: #F4F1EA;
        --sub: #98A0B3;
    }

    html, body, .stApp, .main, [data-testid="stAppViewContainer"], [data-testid="stHeader"], .block-container {
        background: transparent !important;
    }
    [data-testid="stAppViewContainer"] {
        background-color: #0C0E14 !important;
    }
    #MainMenu, footer, .stDeployButton { display: none !important; }
    [data-testid="stToolbar"] { visibility: hidden !important; }

    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 3rem !important;
        max-width: 1080px !important;
        position: relative;
        z-index: 2;
    }

    p, div, li, label, span {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: var(--text);
    }
    h1, h2, h3, h4 {
        font-family: 'Space Grotesk', sans-serif !important;
        letter-spacing: -0.025em !important;
        color: var(--text);
    }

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

    /* Buttons */
    .stButton > button {
        background: rgba(244, 241, 234, 0.04) !important;
        color: #E2DFD7 !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 600 !important;
        font-size: 13px !important;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        height: 42px !important;
        padding: 0 22px !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        background: rgba(108, 140, 255, 0.12) !important;
        color: #FFFFFF !important;
        border-color: var(--indigo) !important;
        transform: translateY(-1px) !important;
    }
    .cta-grad > div > button {
        background: linear-gradient(135deg, #FF6B4A 0%, #FF8E53 100%) !important;
        color: #0C0E14 !important;
        font-weight: 700 !important;
        border: none !important;
        box-shadow: 0 8px 24px rgba(255, 107, 74, 0.24) !important;
    }
    .cta-grad > div > button:hover {
        color: #0C0E14 !important;
        box-shadow: 0 12px 30px rgba(255, 107, 74, 0.36) !important;
    }

    /* Cards & Top Strip */
    .panel-card {
        background: var(--surface);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 24px 26px;
        margin-bottom: 20px;
        transition: border-color 0.2s ease, background 0.2s ease;
    }
    .panel-card:hover {
        border-color: var(--border-hi);
        background: var(--surface-hi);
    }
    .panel-label {
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 11px;
        font-weight: 700;
        color: var(--sub) !important;
        text-transform: uppercase;
        letter-spacing: 0.09em;
        margin-bottom: 14px;
        border-bottom: 1px solid var(--border);
        padding-bottom: 10px;
    }
    .metric-strip {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 14px;
        margin-bottom: 22px;
    }
    .metric-tile {
        background: var(--surface);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 18px 20px;
    }
    .metric-tile .k {
        font-size: 11px;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--sub) !important;
        font-weight: 700;
        margin-bottom: 6px;
    }
    .metric-tile .v {
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 1.65rem;
        font-weight: 700;
        line-height: 1.1;
    }

    .pill-tag {
        border-radius: 999px;
        padding: 4px 12px;
        font-size: 12px;
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }
    .pill-tag.warn {
        background: rgba(251, 191, 36, 0.12);
        color: #FCD34D !important;
        border: 1px solid rgba(251, 191, 36, 0.28);
    }
    .pill-tag.ok {
        background: rgba(108, 140, 255, 0.14);
        color: #A5B8FF !important;
        border: 1px solid rgba(108, 140, 255, 0.3);
    }
    .doc-pane {
        background: rgba(11, 13, 19, 0.85);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 18px;
        height: 420px;
        overflow-y: auto;
        font-size: 13px;
        line-height: 1.7;
        white-space: pre-wrap;
    }

    /* Tabs */
    [data-baseweb="tab-list"] {
        gap: 10px;
        margin-bottom: 22px;
        background: rgba(20, 23, 32, 0.78);
        padding: 7px;
        border-radius: 14px;
        border: 1px solid var(--border);
    }
    [data-baseweb="tab"] {
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 600 !important;
        color: var(--sub) !important;
        background: transparent !important;
        border-radius: 10px !important;
        padding: 9px 18px !important;
        border: 1px solid transparent !important;
    }
    [aria-selected="true"] {
        color: #0C0E14 !important;
        background: linear-gradient(135deg, #FF6B4A 0%, #FF8E53 100%) !important;
        font-weight: 700 !important;
    }

    /* Inputs */
    textarea, [data-testid="stTextInput"] input {
        background: rgba(11, 13, 19, 0.88) !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
        font-size: 13px !important;
    }

    /* File uploader — clean text only */
    [data-testid="stFileUploader"] [data-testid="stWidgetLabel"],
    [data-testid="stFileUploader"] label { display: none !important; }
    [data-testid="stFileUploaderDropzoneInstructions"] { display: none !important; }
    [data-testid="stFileUploaderDropzone"] {
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        min-height: 70px !important;
        padding: 14px !important;
        background: rgba(20, 23, 32, 0.55) !important;
    }
    [data-testid="stFileUploaderDropzone"] button > * { display: none !important; }
    [data-testid="stFileUploaderDropzone"] button {
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        min-width: 240px !important;
        height: 50px !important;
        padding: 0 32px !important;
        background: rgba(108, 140, 255, 0.12) !important;
        border: 1px solid rgba(108, 140, 255, 0.45) !important;
        border-radius: 12px !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
    }
    [data-testid="stFileUploaderDropzone"] button:hover {
        border-color: var(--accent) !important;
        background: rgba(255, 107, 74, 0.14) !important;
        transform: translateY(-1px) !important;
    }
    [data-testid="stFileUploaderDropzone"] button::after {
        content: "Select Resume PDF";
        font-size: 13.5px !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: 0.08em !important;
        color: #F4F1EA !important;
        text-transform: uppercase !important;
        display: inline !important;
    }
    </style>
    """)

    # Subtle dot-matrix + soft top horizon glow (no moving particles)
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
          background-color: #0C0E14;
          background-image: radial-gradient(rgba(244, 241, 234, 0.08) 1px, transparent 1px);
          background-size: 28px 28px;
          overflow: hidden;
          position: relative;
        }
        .top-wash {
          position: absolute;
          top: -180px;
          left: 50%;
          transform: translateX(-50%);
          width: 820px;
          height: 380px;
          background: radial-gradient(ellipse at center, rgba(108, 140, 255, 0.11), rgba(255, 107, 74, 0.05) 55%, transparent 75%);
          pointer-events: none;
        }
        .vignette {
          position: absolute;
          inset: 0;
          background: radial-gradient(circle at 50% 40%, transparent 30%, #0C0E14 95%);
          pointer-events: none;
        }
      </style>
    </head>
    <body>
      <div class="top-wash"></div>
      <div class="vignette"></div>
    </body>
    </html>
    """, height=1)

    skill_categories = {
        "Frontend": ["html", "css", "javascript", "react", "vue", "tailwind"],
        "Backend":  ["python", "java", "c++", "node", "django", "fastapi", "rest apis"],
        "Database": ["sql", "mysql", "mongodb", "postgresql", "redis"],
        "DevOps":   ["git", "github", "aws", "docker", "ci/cd", "kubernetes"],
    }
    skills_db = [s for cat in skill_categories.values() for s in cat]

    def extract_text_from_pdf(file):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                ex = page.extract_text()
                if ex:
                    text += ex.lower() + "\n"
        return text

    top_l, top_r = st.columns([6, 2])
    with top_l:
        if st.button("← Home"):
            switch_page_callback("home")
    with top_r:
        if st.session_state.analyzed and st.button("Reset File", use_container_width=True):
            st.session_state.analyzed = False
            st.session_state.full_rewrite = None
            st.rerun()

    st.html("""
    <div style="margin: 1rem 0 1.6rem 0;">
        <span style="font-size:11px;letter-spacing:0.15em;text-transform:uppercase;color:#FF6B4A;font-weight:700;">Resume &amp; Interview Studio</span>
        <h1 style="font-size:2.6rem;font-weight:700;margin:6px 0 8px 0;">Resume <span style="color:#6C8CFF;">Workbench</span></h1>
        <p style="color:#98A0B3;font-size:14px;max-width:620px;margin:0;line-height:1.6;">Scan skill coverage, benchmark against job descriptions, polish bullet impact, and run voice mock rounds.</p>
    </div>
    """)

    st.html("""<div class="panel-card"><div style="font-family:'Space Grotesk',sans-serif;font-size:14px;font-weight:700;color:#F4F1EA;margin-bottom:4px;">Groq API Key</div><div style="font-size:13px;color:#98A0B3;margin-bottom:12px;">Required for full profile rewrites and AI interview question generation.</div>""")
    api_key = st.text_input("Groq Token", type="password", placeholder="gsk_...", label_visibility="collapsed")
    st.html("</div>")

    if not st.session_state.analyzed:
        st.html("""
        <div style="background:rgba(20,23,32,0.65);backdrop-filter:blur(12px);border:1px dashed rgba(244,241,234,0.14);border-radius:18px;padding:28px;text-align:center;margin-bottom:14px;">
            <h3 style="margin:0 0 6px 0;font-size:1.55rem;font-weight:700;">Upload Resume PDF</h3>
            <p style="color:#98A0B3;margin:0;font-size:13.5px;">ATS Keyword Check · Impact Rewrite · Voice Interview</p>
        </div>
        """)
        uploaded_file = st.file_uploader("", type=["pdf"], label_visibility="collapsed")

        if uploaded_file:
            loader_slot = st.empty()
            steps = [
                "Extracting PDF text blocks",
                "Mapping technical skill keywords",
                "Scoring ATS readiness",
                "Preparing workbench modules",
            ]
            for idx in range(len(steps) + 1):
                html = """<div style="background:rgba(20,23,32,0.92);border:1px solid rgba(244,241,234,0.1);border-radius:16px;padding:28px;max-width:440px;margin:12px auto;">"""
                for i, label in enumerate(steps):
                    if i < idx:
                        html += f"<div style='color:#6C8CFF;font-size:13.5px;margin:11px 0;display:flex;align-items:center;gap:10px;'><span>✓</span>{label}</div>"
                    elif i == idx:
                        html += f"<div style='color:#F4F1EA;font-size:13.5px;margin:11px 0;font-weight:600;display:flex;align-items:center;gap:10px;'><span style='display:inline-block;width:12px;height:12px;border:2px solid rgba(255,107,74,0.25);border-top-color:#FF6B4A;border-radius:50%;animation:spin 0.8s linear infinite;'></span>{label}...</div>"
                    else:
                        html += f"<div style='color:#5B6275;font-size:13.5px;margin:11px 0;display:flex;align-items:center;gap:10px;'><span>·</span>{label}</div>"
                html += "</div><style>@keyframes spin{100%{transform:rotate(360deg);}}</style>"
                loader_slot.html(html)
                if idx < len(steps):
                    time.sleep(0.45)

            extracted_text = extract_text_from_pdf(uploaded_file)
            st.session_state.resume_text = extracted_text
            st.session_state.skills = [s for s in skills_db if s.lower() in extracted_text]
            st.session_state.ats_score = round(min((len(st.session_state.skills) / 12) * 100, 95))
            bullet_sentences = [s.strip() for s in extracted_text.replace("\n", ". ").split(".") if len(s.split()) > 5]
            weak = [s for s in bullet_sentences if not any(c.isdigit() for c in s)]
            st.session_state.original_bullet = weak[0] if weak else "Worked with engineers to deploy and build backend code services."
            st.session_state.enhanced_bullet = "Spearheaded microservice deployments that optimized runtime efficiency by 35% and removed system infrastructure latency blocks."
            loader_slot.empty()
            st.session_state.analyzed = True
            st.rerun()

    if st.session_state.analyzed:
        score = st.session_state.ats_score
        score_color = "#FF6B4A" if score >= 75 else ("#FBBF24" if score >= 45 else "#FB7185")

        st.html(f"""
        <div class="metric-strip">
            <div class="metric-tile">
                <div class="k">ATS Readiness</div>
                <div class="v" style="color:{score_color};">{score}<span style="font-size:14px;color:#98A0B3;font-weight:500;">/100</span></div>
            </div>
            <div class="metric-tile">
                <div class="k">Skills Detected</div>
                <div class="v" style="color:#F4F1EA;">{len(st.session_state.skills)} <span style="font-size:13px;color:#98A0B3;font-weight:500;">matched</span></div>
            </div>
            <div class="metric-tile">
                <div class="k">Parser Status</div>
                <div style="margin-top:4px;"><span class="pill-tag ok">Clean Extract</span></div>
            </div>
            <div class="metric-tile">
                <div class="k">Metrics Signal</div>
                <div style="margin-top:4px;"><span class="pill-tag warn">Needs Quantifying</span></div>
            </div>
        </div>
        """)

        tab1, tab2, tab3, tab4 = st.tabs([
            "Skill Radar & Simulator",
            "JD Keyword Match",
            "Bullet & Resume Rewrite",
            "Voice Interview",
        ])

        with tab1:
            st.html("""<div class="panel-card"><div class="panel-label">Category Coverage Radar</div>""")
            scores = {k: min(5, sum(1 for s in v if s in st.session_state.skills) * 2) for k, v in skill_categories.items()}
            labels = list(scores.keys()) + [list(scores.keys())[0]]
            vals = list(scores.values()) + [list(scores.values())[0]]
            fig = go.Figure(
                data=go.Scatterpolar(
                    r=vals,
                    theta=labels,
                    fill="toself",
                    fillcolor="rgba(108, 140, 255, 0.16)",
                    line=dict(color="#6C8CFF", width=2),
                    marker=dict(color="#FF6B4A", size=7),
                )
            )
            fig.update_layout(
                polar=dict(
                    radialaxis=dict(visible=False, range=[0, 5]),
                    angularaxis=dict(
                        tickfont=dict(color="#98A0B3", size=11, family="Plus Jakarta Sans"),
                        linecolor="rgba(244, 241, 234, 0.08)",
                    ),
                    bgcolor="rgba(0,0,0,0)",
                ),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                showlegend=False,
                margin=dict(l=40, r=40, t=24, b=24),
                height=265,
            )
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
            st.html("</div>")

            st.html("""<div class="panel-card" style="border-left:3px solid #FF6B4A;"><div class="panel-label" style="color:#FF6B4A;">What-If Skill Simulator</div><p style="color:#98A0B3;font-size:13px;margin-bottom:12px;">Pick an unmapped skill to preview how your readiness score responds.</p>""")
            unowned = [s for s in skills_db if s not in st.session_state.skills]
            sim = st.selectbox("Simulate skill:", ["Select a skill..."] + sorted(unowned), label_visibility="collapsed")
            if sim and sim != "Select a skill...":
                new_score = round(min(((len(st.session_state.skills) + 1) / 12) * 100, 98))
                st.html(f"""<div style="margin-top:10px;font-weight:600;font-size:13.5px;color:#FF8A70;">Adding <b>{sim.title()}</b> lifts score to <b>{new_score}/100</b> (+{new_score - score} pts)</div>""")
            st.html("</div>")

        with tab2:
            st.html("""<div class="panel-card"><div class="panel-label">Job Description Comparison</div><p style="color:#98A0B3;font-size:13.5px;margin:0 0 14px 0;">Paste a job description below to check matched and missing technical terms.</p></div>""")
            jd = st.text_area("Job Description", height=150, placeholder="Paste role requirements here...", label_visibility="collapsed")
            if jd:
                jd_skills = set(s for s in skills_db if s.lower() in jd.lower())
                matched = jd_skills & set(st.session_state.skills)
                missing = jd_skills - set(st.session_state.skills)
                st.html("""<div class="panel-card">""")
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown("<span style='font-family:Space Grotesk;font-size:11px;font-weight:700;color:#FF6B4A;letter-spacing:0.06em;display:block;margin-bottom:8px;'>MISSING KEYWORDS</span>", unsafe_allow_html=True)
                    st.write(", ".join(f"*{t.title()}*" for t in missing) if missing else "No missing tracked skills.")
                with c2:
                    st.markdown("<span style='font-family:Space Grotesk;font-size:11px;font-weight:700;color:#6C8CFF;letter-spacing:0.06em;display:block;margin-bottom:8px;'>MATCHED SKILLS</span>", unsafe_allow_html=True)
                    st.write(", ".join(t.title() for t in matched) if matched else "No overlapping skills found.")
                st.html("</div>")

        with tab3:
            st.html("""<div class="panel-card"><div class="panel-label">Resume Rewrite Engine</div><p style="color:#98A0B3;font-size:13.5px;margin:0 0 14px 0;">Generate a clearer, impact-focused version of your resume via Groq.</p></div>""")
            st.markdown('<div class="cta-grad">', unsafe_allow_html=True)
            do_rewrite = st.button("Rewrite Full Resume", use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

            if do_rewrite:
                if not api_key:
                    st.error("Please enter your Groq API Key above.")
                else:
                    with st.spinner("Generating optimized resume draft..."):
                        try:
                            r = Groq(api_key=api_key).chat.completions.create(
                                model=GROQ_MODEL,
                                messages=[{
                                    "role": "user",
                                    "content": f"Rewrite this resume to be polished and impactful with clear action verbs and metrics. Return ONLY the rewritten text.\n\n{st.session_state.resume_text}",
                                }],
                                temperature=0.6,
                            )
                            st.session_state.full_rewrite = r.choices[0].message.content
                        except Exception as e:
                            st.error(f"API Error: {e}")

            if st.session_state.full_rewrite:
                st.html("""<div style='margin:20px 0 10px 0;font-family:Space Grotesk;font-size:13px;font-weight:700;color:#6C8CFF;'>Before vs. After</div>""")
                p1, p2 = st.columns(2)
                with p1:
                    st.html(f"""<div class="doc-pane"><span style="color:#98A0B3;font-weight:700;display:block;margin-bottom:10px;font-size:11px;">ORIGINAL EXTRACT</span>{st.session_state.resume_text}</div>""")
                with p2:
                    st.html(f"""<div class="doc-pane" style="border-color:rgba(255,107,74,0.45);"><span style="color:#FF6B4A;font-weight:700;display:block;margin-bottom:10px;font-size:11px;">AI REWRITTEN DRAFT</span>{st.session_state.full_rewrite}</div>""")
                st.markdown("<br>", unsafe_allow_html=True)
                st.download_button(
                    "Download Rewritten Resume (.txt)",
                    data=st.session_state.full_rewrite,
                    file_name="Rewritten_Resume.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
            else:
                st.html("""<div class="panel-card" style="margin-top:16px;"><div style="font-size:13.5px;font-weight:600;margin-bottom:10px;">Line Upgrade Sample</div>""")
                toggle = st.radio("Sample mode", ["Original Line", "Upgraded Line"], horizontal=True, label_visibility="collapsed")
                if toggle == "Original Line":
                    st.warning(st.session_state.original_bullet)
                else:
                    st.success(st.session_state.enhanced_bullet)
                st.html("</div>")

        with tab4:
            st.html("""<div class="panel-card"><div class="panel-label">Voice Mock Interview</div><p style="color:#98A0B3;font-size:13.5px;margin:0 0 14px 0;">Practice answering technical questions tailored to your detected skills.</p></div>""")

            if st.button("New Interview Question", key="voice_trigger"):
                if not api_key:
                    st.error("Enter your Groq API key above first.")
                else:
                    with st.spinner("Generating question..."):
                        try:
                            r = Groq(api_key=api_key).chat.completions.create(
                                model=GROQ_MODEL,
                                messages=[
                                    {"role": "system", "content": "Generate ONE technical interview question. No intro text."},
                                    {"role": "user", "content": f"Skills: {', '.join(st.session_state.skills)}"},
                                ],
                                temperature=0.8,
                            )
                            st.session_state.voice_q = r.choices[0].message.content.strip()
                            st.session_state.voice_transcript = None
                            st.session_state.voice_eval = None
                        except Exception as e:
                            st.error(f"Error: {e}")

            if st.session_state.voice_q:
                st.html(f"""<div class="panel-card" style="border-color:rgba(108,140,255,0.35);"><div style="font-size:11px;text-transform:uppercase;color:#6C8CFF;font-weight:700;letter-spacing:0.06em;margin-bottom:6px;">Question</div><div style="font-family:Space Grotesk;font-size:1.1rem;font-weight:600;line-height:1.5;">{st.session_state.voice_q}</div></div>""")
                if st.button("Speak Question"):
                    components.html(
                        f"""<script>window.speechSynthesis.cancel();const u=new SpeechSynthesisUtterance({json.dumps(st.session_state.voice_q)});u.rate=0.95;window.speechSynthesis.speak(u);</script>""",
                        height=0,
                    )

                st.markdown("<br><span style='font-size:12px;font-weight:700;color:#98A0B3;text-transform:uppercase;letter-spacing:0.06em;'>Record Answer</span>", unsafe_allow_html=True)
                audio_in = st.audio_input("", label_visibility="collapsed", key="native_audio")
                if audio_in:
                    audio_bytes = audio_in.read()
                    if audio_bytes and len(audio_bytes) > 2000 and st.session_state.voice_transcript is None:
                        with st.spinner("Transcribing audio..."):
                            try:
                                st.session_state.voice_transcript = Groq(api_key=api_key).audio.transcriptions.create(
                                    file=("answer.wav", audio_bytes),
                                    model="whisper-large-v3",
                                    response_format="text",
                                )
                                st.rerun()
                            except Exception as e:
                                st.error(f"Transcription error: {e}")

            if st.session_state.voice_transcript:
                st.html(f"""<div class="panel-card" style="border-left:3px solid #6C8CFF;"><div style="font-size:10px;color:#6C8CFF;font-weight:700;text-transform:uppercase;margin-bottom:6px;">Transcript</div><div style="font-style:italic;font-size:13.5px;line-height:1.6;">"{st.session_state.voice_transcript}"</div></div>""")
                if st.button("Score My Answer"):
                    with st.spinner("Evaluating response..."):
                        try:
                            ev = Groq(api_key=api_key).chat.completions.create(
                                model=GROQ_MODEL,
                                messages=[
                                    {"role": "system", "content": "Evaluate the candidate answer. Give Score X/10, strengths, and areas to improve. Keep it concise."},
                                    {"role": "user", "content": f"Q: {st.session_state.voice_q}\nA: {st.session_state.voice_transcript}"},
                                ],
                                temperature=0.4,
                            )
                            st.session_state.voice_eval = ev.choices[0].message.content
                        except Exception as e:
                            st.error(f"Error: {e}")

            if st.session_state.voice_eval:
                st.html(f"""<div class="panel-card" style="border-color:rgba(255,107,74,0.35);"><div style="font-family:'Space Grotesk';font-size:14px;font-weight:700;color:#FF6B4A;margin-bottom:10px;">Feedback</div><div style="font-size:13.5px;line-height:1.7;white-space:pre-wrap;">{st.session_state.voice_eval}</div></div>""")
                if st.button("Next Follow-Up", use_container_width=True):
                    with st.spinner("Creating follow-up..."):
                        try:
                            fu = Groq(api_key=api_key).chat.completions.create(
                                model=GROQ_MODEL,
                                messages=[{
                                    "role": "user",
                                    "content": f"Question: '{st.session_state.voice_q}'. Answer: '{st.session_state.voice_transcript}'. Ask ONE short technical follow-up question.",
                                }],
                                temperature=0.7,
                            )
                            st.session_state.voice_q = fu.choices[0].message.content.strip()
                            st.session_state.voice_transcript = None
                            st.session_state.voice_eval = None
                            st.rerun()
                        except Exception:
                            pass

    else:
        st.html("""
        <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding:4rem 2rem;text-align:center;background:rgba(20,23,32,0.58);backdrop-filter:blur(12px);border:1px dashed rgba(244,241,234,0.12);border-radius:18px;margin-top:1.5rem;">
            <h3 style="font-size:1.35rem;margin:0 0 6px 0;">No Resume Loaded Yet</h3>
            <p style="color:#98A0B3;font-size:13.5px;max-width:400px;margin:0;line-height:1.6;">Upload a PDF file above to unlock skill mapping, JD matching, rewrites, and voice practice.</p>
        </div>
        """)

    st.html("""<div style="border-top:1px solid rgba(244,241,234,0.06);margin-top:3.5rem;text-align:center;padding:20px;color:#6E7588;font-size:12px;">Resume &amp; Interview Studio</div>""")
