"""TruthLens AI 2.0 — Premium Home Page. NeuraFlow deep blue aesthetic."""
import streamlit as st
from components.footer import render_footer


def _nav(page: str):
    st.session_state.page = page
    st.rerun()


def render_home():
    # ── HERO ─────────────────────────────────────────────────
    # ONE single st.markdown block — no nested calls, no HTML comments inside
    st.markdown(
        """
        <div class="hero-outer">
          <div class="hero-orb"></div>
          <div class="hero-beam"></div>
          <div class="hero-ring"></div>
          <div class="hero-particle" style="width:3px;height:3px;background:rgba(59,130,246,.50);top:18%;left:12%;--dur:7s;--delay:0s;"></div>
          <div class="hero-particle" style="width:4px;height:4px;background:rgba(139,92,246,.40);top:30%;right:10%;--dur:9s;--delay:1s;"></div>
          <div class="hero-particle" style="width:2px;height:2px;background:rgba(6,182,212,.55);top:60%;left:8%;--dur:6s;--delay:2s;"></div>
          <div class="hero-particle" style="width:3px;height:3px;background:rgba(59,130,246,.35);top:68%;right:14%;--dur:8s;--delay:.5s;"></div>
          <div class="hero-live-badge">
            <span class="hero-live-dot"></span>
            Multi-Agent AI &middot; Powered by Gemini 2.0 &middot; Live System
          </div>
          <h1 class="hero-title">
            Verify The Truth<br>
            <span class="grad">At AI Scale</span>
          </h1>
          <p class="hero-sub">
            TruthLens AI 2.0 is a production-grade misinformation, deepfake, and
            document-forgery verification platform. Six specialized AI agents
            grounded in real forensic signals &mdash; not LLM guesses.
          </p>
          <div class="hero-cta-row">
            <a href="?page=Detection" target="_self" class="btn-outline-v3">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
              Start Analyzing
            </a>
            <a href="https://youtu.be/Xtpba5MQr2U?si=yIaBrIja7Me6vB7S" target="_blank" rel="noopener noreferrer" class="btn-outline-v3">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 3 19 12 5 21 5 3"/></svg>
              Watch Demo
            </a>
          </div>
          <div class="hero-dashboard-wrap">
            <div class="dash-floating-card" style="top:-30px;left:-16px;animation-delay:0s;min-width:144px;">
              <div class="dfc-label">Analyses Today</div>
              <div class="dfc-value">1,284</div>
              <div class="dfc-sub" style="color:#10B981;">+12% vs yesterday</div>
            </div>
            <div class="dash-floating-card" style="top:-18px;right:-8px;animation-delay:1.5s;min-width:162px;">
              <div class="dfc-label">Latest Verdict</div>
              <div class="dfc-value" style="color:#FCA5A5;">LIKELY FALSE</div>
              <div class="dfc-sub">Confidence: 94.2%</div>
            </div>
            <div class="hero-dashboard-frame">
              <div class="hero-dash-topbar">
                <div class="dash-dot red"></div>
                <div class="dash-dot yellow"></div>
                <div class="dash-dot green"></div>
                <div class="dash-topbar-title">TruthLens AI 2.0 &mdash; Verification Platform</div>
              </div>
              <div class="hero-dash-body">
                <div class="hero-dash-sidebar">
                  <div class="dash-sidebar-brand">
                    <div class="dash-sb-logo">T</div>
                    <div class="dash-sb-name">TruthLens</div>
                  </div>
                  <div class="dash-nav-item active"><div class="dash-nav-dot"></div>Dashboard</div>
                  <div class="dash-nav-item"><div class="dash-nav-dot"></div>Detection</div>
                  <div class="dash-nav-item"><div class="dash-nav-dot"></div>Forensics</div>
                  <div class="dash-nav-item"><div class="dash-nav-dot"></div>Analytics</div>
                  <div class="dash-nav-item"><div class="dash-nav-dot"></div>Settings</div>
                </div>
                <div class="hero-dash-main">
                  <div class="dash-main-greeting">Verification Dashboard</div>
                  <div class="dash-main-sub">
                    <span class="status-dot"></span>
                    6-agent pipeline active &mdash; all systems operational
                  </div>
                  <div class="dash-kpi-row">
                    <div class="dash-mini-kpi">
                      <div class="dash-kpi-num">98.4%</div>
                      <div class="dash-kpi-lbl">Accuracy</div>
                    </div>
                    <div class="dash-mini-kpi">
                      <div class="dash-kpi-num">3.2s</div>
                      <div class="dash-kpi-lbl">Avg. Time</div>
                    </div>
                    <div class="dash-mini-kpi">
                      <div class="dash-kpi-num">5,418</div>
                      <div class="dash-kpi-lbl">Total Analyses</div>
                    </div>
                  </div>
                  <div class="dash-progress-row">
                    <div class="dash-progress-lbl">
                      <span style="font-size:.70rem;color:#94A3B8;">Agent pipeline confidence</span>
                      <em style="font-size:.70rem;color:#60A5FA;font-style:normal;font-weight:600;">94%</em>
                    </div>
                    <div class="dash-progress-track">
                      <div class="dash-progress-fill" style="width:94%"></div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div class="stats-strip">
            <div class="stat-cell"><div class="stat-val">6</div><div class="stat-lbl">AI Agents</div></div>
            <div class="stat-cell"><div class="stat-val">12+</div><div class="stat-lbl">Forensic Signals</div></div>
            <div class="stat-cell"><div class="stat-val">RAG</div><div class="stat-lbl">Evidence Retrieval</div></div>
            <div class="stat-cell"><div class="stat-val">3</div><div class="stat-lbl">Detection Modes</div></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Functional nav buttons below hero
    _spacer, cb1, cb2, cb3, _spacer2 = st.columns([1.5, 1, 1, 1, 1.5])
    with cb1:
        if st.button("Analyze Text", key="hero_fn", use_container_width=True):
            _nav("Detection")
    with cb2:
        if st.button("Detect Deepfake", key="hero_df", use_container_width=True):
            _nav("Detection")
    with cb3:
        if st.button("Verify Document", key="hero_doc", use_container_width=True):
            _nav("Forensics")

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── THE PROBLEM ────────────────────────────────────────────
    st.markdown(
        """
        <div class="section-wrap">
          <div class="section-eyebrow">The Challenge We Solve</div>
          <div class="section-title" style="margin-top:14px;">
            Misinformation Is a <span class="grad-text">Global Crisis</span>
          </div>
          <div class="section-sub">
            Synthetic media, fabricated claims, and forged credentials are eroding
            public trust at unprecedented scale.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    pc1, pc2, pc3, pc4 = st.columns(4)
    problems = [
        ("red",    "Spread Rate",      "6x",     "Misinformation Velocity",
         "False content travels six times faster than accurate content on social platforms."),
        ("yellow", "Scale",            "3.2B",   "Synthetic Media Files",
         "Billions of AI-generated media files are in active circulation globally."),
        ("purple", "Public Concern",   "85%",    "Trust Deficit",
         "People report difficulty distinguishing authentic from AI-generated media."),
        ("cyan",   "Credential Fraud", "1 in 5", "Document Forgeries",
         "Forged certificates and IDs remain a persistent fraud vector in hiring."),
    ]
    for col, (cls, tag, stat, title, desc) in zip([pc1, pc2, pc3, pc4], problems):
        with col:
            st.markdown(
                f"""
                <div class="problem-card {cls}">
                  <div class="prob-tag prob-tag-{cls}">{tag}</div>
                  <div class="prob-title">{title}</div>
                  <div class="prob-desc">{desc}</div>
                  <div class="prob-stat prob-stat-{cls}">{stat}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        """
        <div class="why-matters">
          <div>
            <div class="why-matters-title">Why TruthLens 2.0 is different</div>
            <div class="why-matters-desc">
              Most "AI fact-checkers" are a single LLM prompt. TruthLens 2.0 is a
              complete pipeline: independent linguistic forensics, RAG-grounded evidence
              retrieval, multi-agent reasoning, and a transparent chain of evidence for
              every verdict &mdash; no black boxes, no guesswork.
            </div>
          </div>
          <div class="why-matters-tags">
            <span class="wm-tag wm-tag-cyan">Evidence-Grounded</span>
            <span class="wm-tag wm-tag-purple">Multi-Agent</span>
            <span class="wm-tag wm-tag-green">Explainable AI</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── THREE DETECTION ENGINES ────────────────────────────────
    st.markdown(
        """
        <div class="section-wrap">
          <div class="section-eyebrow">Core Capabilities</div>
          <div class="section-title" style="margin-top:14px;">
            Three Detection <span class="grad-text">Engines</span>
          </div>
          <div class="section-sub">
            Text, visual media, and official documents — each engine applies its own
            forensic methodology through one unified platform.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    fc1, fc2, fc3 = st.columns(3)

    _svg_doc = """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--p-light)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>"""
    _svg_img = """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--p-light)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg>"""
    _svg_chk = """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--p-light)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>"""

    def _feature_card(icon_svg, label, title, sub, items):
        checks = "".join(f'<li class="fc-item"><span class="fc-check">&#10003;</span>{i}</li>' for i in items)
        return f"""
        <div class="feature-card">
          <div class="fc-icon-wrap">{icon_svg}</div>
          <div class="fc-label">{label}</div>
          <div class="fc-title">{title}</div>
          <div class="fc-sub">{sub}</div>
          <ul class="fc-list">{checks}</ul>
        </div>
        """

    with fc1:
        st.markdown(_feature_card(
            _svg_doc, "Text Intelligence", "Misinformation Detection",
            "Linguistic forensics combined with RAG-grounded multi-agent fact-checking — deep, evidence-based verdicts with full reasoning chains.",
            ["Clickbait &amp; Propaganda Scoring", "Claim Extraction &amp; Verification",
             "Wikipedia + Web Evidence Retrieval", "6-Agent Reasoning Pipeline", "Explainable Reasoning Chains"]
        ), unsafe_allow_html=True)
        if st.button("Try Text Detection", key="cta_fn", use_container_width=True):
            _nav("Detection")

    with fc2:
        st.markdown(_feature_card(
            _svg_img, "Vision Intelligence", "Deepfake &amp; Image Forensics",
            "Real pixel-level forensic signals — ELA, EXIF, noise analysis — combined with Gemini Vision AI for multi-layer verification.",
            ["Error Level Analysis (ELA)", "EXIF &amp; Metadata Forensics",
             "Noise &amp; Compression Analysis", "Edge Consistency Detection", "Gemini Vision AI Cross-Check"]
        ), unsafe_allow_html=True)
        if st.button("Try Image Detection", key="cta_df", use_container_width=True):
            _nav("Detection")

    with fc3:
        st.markdown(_feature_card(
            _svg_chk, "Document Intelligence", "Credential Verification",
            "OCR-driven template matching and AI forgery detection for certificates, IDs, and academic documents.",
            ["OCR Text Extraction", "Template Field Matching",
             "Date &amp; Font Consistency Checks", "AI-Powered Forgery Detection", "Authenticity Scoring"]
        ), unsafe_allow_html=True)
        if st.button("Try Document Verification", key="cta_doc", use_container_width=True):
            _nav("Forensics")

    st.markdown(
        """
        <div class="integration-bar">
          <div>
            <div class="ib-title">Unified Platform</div>
            <div class="ib-desc">Text, image, and document engines share one database, one analytics dashboard, and one continuous-learning feedback loop.</div>
          </div>
          <span class="ib-link">View Architecture &rarr;</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── PIPELINE ───────────────────────────────────────────────
    st.markdown(
        """
        <div class="section-wrap">
          <div class="section-eyebrow">System Architecture</div>
          <div class="section-title" style="margin-top:14px;">
            From <span class="grad-text">Input</span> to <span class="grad-text">Verdict</span>
          </div>
          <div class="section-sub">
            Every piece of content flows through the same eight-stage pipeline &mdash;
            no shortcuts, no single-prompt black boxes.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    steps = [
        ("01", "Feature Extraction",
         "Linguistic signals — clickbait, emotional tone, urgency, propaganda — computed locally, no LLM required."),
        ("02", "Evidence Collection",
         "RAG pipeline queries Wikipedia and the web for evidence relevant to each extracted claim."),
        ("03", "Claim Verification",
         "Each claim is cross-checked against retrieved evidence and classified as supported, contradicted, or unverified."),
        ("04", "Multi-Agent Reasoning",
         "Six agents collaborate on a calibrated verdict with full chain-of-thought reasoning."),
        ("05", "Risk Scoring",
         "Linguistic risk and claim-verification outcomes are combined into a single calibrated fake score."),
        ("06", "Explainable Reasoning",
         "A step-by-step chain shows exactly how every verdict was reached — no black box."),
        ("07", "Continuous Learning",
         "User feedback is logged and tracked toward ongoing model improvement over time."),
        ("08", "Forensics & Documents",
         "Images get ELA, EXIF, noise analysis; documents get OCR, template matching, and forgery scoring."),
    ]
    row1 = st.columns(4)
    row2 = st.columns(4)
    for col, (num, title, desc) in zip(row1 + row2, steps):
        with col:
            st.markdown(
                f"""<div class="step-card">
                  <div class="step-num-badge">Stage {num}</div>
                  <div class="step-title">{title}</div>
                  <div class="step-desc">{desc}</div>
                </div>""",
                unsafe_allow_html=True,
            )

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── SIX AGENTS ─────────────────────────────────────────────
    st.markdown(
        """
        <div class="section-wrap">
          <div class="section-eyebrow">Multi-Agent System</div>
          <div class="section-title" style="margin-top:14px;">
            Six Agents, <span class="grad-text">One Verdict</span>
          </div>
          <div class="section-sub">
            Each agent has a single responsibility — together they produce a verdict
            that is grounded, explainable, and reproducible.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    agents = [
        ("Agent 01", "Claim Extractor",
         "Identifies verifiable factual claims — statistics, named entities, events — from raw input text."),
        ("Agent 02", "Evidence Finder",
         "Runs the RAG pipeline against Wikipedia and web search to retrieve supporting or contradicting evidence."),
        ("Agent 03", "Fact Checker",
         "Compares each claim against retrieved evidence and classifies it as supported, contradicted, or unverified."),
        ("Agent 04", "Risk Assessor",
         "Combines linguistic risk signals and claim-verification outcomes into a calibrated fake probability score."),
        ("Agent 05", "Explainability Agent",
         "Builds a human-readable, step-by-step reasoning chain explaining exactly why the verdict was reached."),
        ("Agent 06", "Final Judge",
         "Synthesizes all agent outputs into the definitive verdict, trust score, and confidence rating."),
    ]
    a_row1 = st.columns(3)
    a_row2 = st.columns(3)
    for col, (idx, title, desc) in zip(a_row1 + a_row2, agents):
        with col:
            st.markdown(
                f"""<div class="why-card">
                  <div class="wc-index">{idx}</div>
                  <div class="wc-title">{title}</div>
                  <div class="wc-desc">{desc}</div>
                </div>""",
                unsafe_allow_html=True,
            )

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── WHY TRUTHLENS ──────────────────────────────────────────
    st.markdown(
        """
        <div class="section-wrap">
          <div class="section-eyebrow">Platform Advantages</div>
          <div class="section-title" style="margin-top:14px;">
            Why <span class="grad-text">TruthLens 2.0</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    why_items = [
        ("01", "Evidence-Grounded",       "Every verdict is checked against real retrieved evidence via RAG — not LLM intuition alone."),
        ("02", "Real Forensic Signals",   "Image analysis includes ELA, noise, EXIF, and edge detection — fully independent of Gemini."),
        ("03", "Explainable AI",          "A transparent reasoning chain accompanies every verdict — no opaque black-box outputs."),
        ("04", "Continuous Learning",     "User feedback is logged and tracked toward model improvement over time."),
        ("05", "Credential Verification", "Beyond text and images — TruthLens also verifies certificates, IDs, and degrees."),
        ("06", "Local-First Database",    "SQLite-backed analytics track every analysis, claim, and feedback signal persistently."),
    ]
    w_row1 = st.columns(3)
    w_row2 = st.columns(3)
    for col, (idx, title, desc) in zip(w_row1 + w_row2, why_items):
        with col:
            st.markdown(
                f"""<div class="why-card">
                  <div class="wc-index">{idx}</div>
                  <div class="wc-title">{title}</div>
                  <div class="wc-desc">{desc}</div>
                </div>""",
                unsafe_allow_html=True,
            )

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── TEAM ───────────────────────────────────────────────────
    _render_team_cards()
    render_footer()


def _render_team_cards():
    st.markdown(
        """
        <div class="team-section-title">Meet the Team</div>
        <div class="team-section-sub">
            The people behind TruthLens AI &mdash; Team HackManthan, DDUGU Gorakhpur
        </div>
        """,
        unsafe_allow_html=True,
    )

    members = [
        {
            "initials": "SK", "name": "Sujal Kumar Patwa",
            "role": "Team Lead &amp; AI/ML Engineer",
            "responsibilities": [
                "Project architecture and technical direction",
                "Multi-agent pipeline and risk-scoring design",
                "Gemini API integration and prompt engineering",
                "Research methodology and model evaluation",
            ],
            "skills": ["Python", "Gemini AI", "Multi-Agent", "ML"],
            "lead": True,
            "github": "https://github.com/Sujal-CSE25",
            "linkedin": "https://www.linkedin.com/in/sujal-kumar-ddu/",
        },
        {
            "initials": "AM", "name": "Aayush Mani Tripathi",
            "role": "Backend &amp; AI/ML Developer",
            "responsibilities": [
                "Backend architecture, database, and API design",
                "RAG evidence-retrieval pipeline",
                "ML pipeline integration and optimization",
                "Server-side logic and data flow design",
            ],
            "skills": ["Python", "SQLite", "RAG", "APIs"],
            "lead": False,
            "github": "https://github.com/aayushhh1221",
            "linkedin": "https://www.linkedin.com/in/aayush-mani-tripathi-97a767382/",
        },
        {
            "initials": "ON", "name": "Om Narayan",
            "role": "Frontend &amp; UI Developer",
            "responsibilities": [
                "UI architecture and Streamlit frontend",
                "Component system and design implementation",
                "Dashboard and analytics visualizations",
                "CSS design language and visual polish",
            ],
            "skills": ["Streamlit", "CSS", "UX", "Plotly"],
            "lead": False,
            "github": "https://github.com/Om-CSE25",
            "linkedin": "https://www.linkedin.com/in/om-narayana-cse/",
        },
        {
            "initials": "RK", "name": "Ritesh Kumar Gautam",
            "role": "Image AI &amp; QA Engineer",
            "responsibilities": [
                "Image forensics engine (ELA, noise, edge)",
                "Gemini Vision AI integration",
                "End-to-end testing and validation",
                "QA workflows and bug triage",
            ],
            "skills": ["CV", "Gemini Vision", "PIL", "QA"],
            "lead": False,
            "github": "https://github.com/CodeWithRitesh-Collab",
            "linkedin": "https://in.linkedin.com/in/ritesh-gautam-er",
        },
    ]

    t1, t2, t3, t4 = st.columns(4)
    for col, m in zip([t1, t2, t3, t4], members):
        resp_items = "".join(
            f'<li class="tc-resp-item"><span class="tc-resp-dot"></span>{r}</li>'
            for r in m["responsibilities"]
        )
        skill_badges = "".join(f'<span class="tc-badge">{s}</span>' for s in m["skills"])
        lead_badge = '<span class="tc-badge tc-badge-lead">Team Lead</span>' if m["lead"] else ""
        with col:
            st.markdown(
                f"""
                <div class="team-card">
                  <div class="tc-header">
                    <div class="tc-avatar">{m['initials']}</div>
                    <div class="tc-social">
                      <a class="tc-social-link" href="{m['github']}" target="_blank" rel="noopener noreferrer">GH</a>
                      <a class="tc-social-link" href="{m['linkedin']}" target="_blank" rel="noopener noreferrer">in</a>
                    </div>
                  </div>
                  <div class="tc-name">{m['name']}</div>
                  <div class="tc-role">{m['role']}</div>
                  <div class="tc-resp-title">Responsibilities</div>
                  <ul class="tc-resp-list">{resp_items}</ul>
                  <div class="tc-badge-row">{lead_badge}{skill_badges}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
