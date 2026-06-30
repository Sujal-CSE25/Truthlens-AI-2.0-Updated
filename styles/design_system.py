"""
TruthLens AI 2.0 — Premium Design System
Reference: NeuraFlow / Savio blue deep-space aesthetic
Deep navy + center glow orb + glassmorphism panels
"""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700;800&display=swap');

:root {
    --bg:        #020817;
    --bg2:       #030d1f;
    --card:      rgba(8,18,48,0.72);
    --card-s:    rgba(12,24,60,0.60);
    --p:         #3B82F6;
    --p-light:   #60A5FA;
    --p-dark:    #2563EB;
    --p-glow:    rgba(59,130,246,0.35);
    --p-glow2:   rgba(59,130,246,0.15);
    --v:         #8B5CF6;
    --v-glow:    rgba(139,92,246,0.25);
    --s:         #06B6D4;
    --s-glow:    rgba(6,182,212,0.20);
    --green:     #10B981;
    --g-glow:    rgba(16,185,129,0.20);
    --yellow:    #F59E0B;
    --red:       #EF4444;
    --tx:        #F8FAFC;
    --tx-m:      #94A3B8;
    --tx-d:      #475569;
    --border:    rgba(59,130,246,0.20);
    --border-s:  rgba(255,255,255,0.06);
    --border-g:  rgba(255,255,255,0.08);
    --r:         12px;
    --r-sm:      8px;
    --r-lg:      18px;
    --r-xl:      24px;
    --blur:      blur(20px) saturate(180%);
    --blur-lg:   blur(40px);
    --font:      'Inter', sans-serif;
    --font-d:    'Space Grotesk', sans-serif;
}

/* ── STREAMLIT RESET ───────────────────────────── */
.stApp, .stApp > .main, .main, section.main,
.block-container,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"],
[data-testid="stMainBlockContainer"],
[data-testid="stVerticalBlock"],
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stElementContainer"],
[data-testid="column"],
div[class*="stColumn"],
div[class*="css-"],
.element-container, .stMarkdown {
    background: transparent !important;
    background-color: transparent !important;
}

/* ── APP BACKGROUND — deep space blue with center orb ── */
.stApp {
    background-color: var(--bg) !important;
    background-image:
        /* Center radial orb — the signature glow */
        radial-gradient(ellipse 75% 55% at 50% 0%,
            rgba(59,130,246,0.22) 0%,
            rgba(99,102,241,0.14) 30%,
            transparent 65%),
        /* Subtle secondary orb bottom-right */
        radial-gradient(ellipse 50% 40% at 85% 95%,
            rgba(139,92,246,0.10) 0%, transparent 55%),
        /* Very faint left accent */
        radial-gradient(ellipse 40% 35% at 5% 50%,
            rgba(59,130,246,0.06) 0%, transparent 60%),
        /* Micro-grid */
        radial-gradient(circle at 1px 1px,
            rgba(255,255,255,0.015) 1px, transparent 0) !important;
    background-size: 100% 100%, 100% 100%, 100% 100%, 40px 40px !important;
    background-attachment: fixed !important;
    font-family: var(--font) !important;
    color: var(--tx) !important;
}

/* Hide Streamlit chrome */
#MainMenu, footer,
[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
[data-testid="stDeployButton"],
.stDeployButton,
[data-testid="stSidebar"] { display: none !important; }

.block-container {
    max-width: 1240px !important;
    padding: 0 36px 100px !important;
    margin: 0 auto !important;
}

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--p-dark); border-radius: 2px; }

/* ── KEYFRAMES ─────────────────────────────────── */
@keyframes shimmer {
    0%   { background-position: -200% 0; }
    100% { background-position:  200% 0; }
}
@keyframes float {
    0%,100% { transform: translateY(0); }
    50%      { transform: translateY(-8px); }
}
@keyframes fadeInUp {
    from { opacity:0; transform:translateY(22px); }
    to   { opacity:1; transform:translateY(0); }
}
@keyframes fadeInDown {
    from { opacity:0; transform:translateY(-14px); }
    to   { opacity:1; transform:translateY(0); }
}
@keyframes scaleIn {
    from { opacity:0; transform:scale(0.96); }
    to   { opacity:1; transform:scale(1); }
}
@keyframes orb-pulse {
    0%,100% { opacity:0.55; transform:scale(1) translateX(-50%); }
    50%      { opacity:0.72; transform:scale(1.04) translateX(-50%); }
}
@keyframes border-rotate {
    0%   { --angle: 0deg; }
    100% { --angle: 360deg; }
}
@keyframes spin { to { transform: rotate(360deg); } }
@keyframes scan-down {
    0%   { top:0%; opacity:0.9; }
    100% { top:100%; opacity:0; }
}
@keyframes glow-pulse {
    0%,100% { box-shadow: 0 0 20px var(--p-glow); }
    50%      { box-shadow: 0 0 40px var(--p-glow), 0 0 80px var(--p-glow2); }
}
@keyframes live-dot {
    0%,100% { opacity:1; }
    50%      { opacity:0.3; }
}

/* ── NAVBAR ────────────────────────────────────── */
[data-testid="stHorizontalBlock"]:has(.nav-marker) {
    background: rgba(2,8,23,0.80) !important;
    backdrop-filter: var(--blur) !important;
    -webkit-backdrop-filter: var(--blur) !important;
    border-bottom: 1px solid rgba(59,130,246,0.12) !important;
    padding: 0 36px !important;
    position: sticky !important;
    top: 0 !important;
    z-index: 900 !important;
    margin: 0 -36px !important;
    border-radius: 0 !important;
    gap: 0 !important;
    align-items: center !important;
    min-height: 64px !important;
}

[data-testid="stHorizontalBlock"]:has(.nav-marker) > *,
[data-testid="stHorizontalBlock"]:has(.nav-marker) > * > *,
[data-testid="stHorizontalBlock"]:has(.nav-marker) [data-testid="column"],
[data-testid="stHorizontalBlock"]:has(.nav-marker) [data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"]:has(.nav-marker) [data-testid="stElementContainer"],
[data-testid="stHorizontalBlock"]:has(.nav-marker) .stMarkdown {
    background: transparent !important;
    background-color: transparent !important;
}

.nav-brand {
    display: flex; align-items: center; gap: 10px; height: 64px;
}
.nav-logo {
    width: 34px; height: 34px; border-radius: 9px;
    background: linear-gradient(135deg, var(--p), var(--v));
    display: flex; align-items: center; justify-content: center;
    font-family: var(--font-d); font-size: 15px; font-weight: 800; color: #fff;
    box-shadow: 0 0 20px var(--p-glow), 0 4px 12px rgba(0,0,0,0.4);
    flex-shrink: 0;
}
.nav-wordmark {
    font-family: var(--font-d); font-size: 1.02rem; font-weight: 700;
    color: var(--tx); letter-spacing: -0.01em; white-space: nowrap;
}
.nav-wordmark .accent { color: var(--p-light); }
.nav-v {
    font-size: 0.56rem; font-weight: 700; letter-spacing: 0.10em;
    background: rgba(59,130,246,0.15); border: 1px solid rgba(59,130,246,0.30);
    color: var(--p-light); padding: 2px 7px; border-radius: 4px;
}

[data-testid="stHorizontalBlock"]:has(.nav-marker) .stButton > button {
    background: transparent !important;
    color: var(--tx-m) !important;
    border: none !important;
    border-radius: var(--r-sm) !important;
    font-family: var(--font) !important;
    font-size: 0.84rem !important;
    font-weight: 500 !important;
    padding: 7px 14px !important;
    height: 38px !important;
    transition: all 0.2s ease !important;
    box-shadow: none !important;
    white-space: nowrap !important;
}
[data-testid="stHorizontalBlock"]:has(.nav-marker) .stButton > button:hover {
    color: var(--tx) !important;
    background: rgba(59,130,246,0.10) !important;
}
.nav-active-item {
    display: flex; align-items: center; justify-content: center;
    height: 38px; font-size: 0.84rem; font-weight: 600;
    color: var(--p-light);
    background: rgba(59,130,246,0.12);
    border: 1px solid rgba(59,130,246,0.28);
    border-radius: var(--r-sm); padding: 0 14px; white-space: nowrap;
}
.nav-separator {
    border: none;
    border-top: 1px solid rgba(59,130,246,0.08);
    margin: 0;
}

/* ── GLOBAL BUTTONS ────────────────────────────── */
.stButton > button {
    background: linear-gradient(135deg, var(--p), var(--p-dark)) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--r-sm) !important;
    font-family: var(--font) !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    padding: 10px 22px !important;
    transition: all 0.22s cubic-bezier(0.34,1.56,0.64,1) !important;
    box-shadow: 0 2px 16px var(--p-glow) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) scale(1.01) !important;
    box-shadow: 0 8px 28px var(--p-glow) !important;
}

/* ── TABS ──────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(8,18,48,0.60) !important;
    border-radius: var(--r) !important;
    padding: 4px !important;
    gap: 4px !important;
    border: 1px solid var(--border-s) !important;
    backdrop-filter: var(--blur) !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border-radius: 10px !important;
    color: var(--tx-m) !important;
    font-family: var(--font) !important;
    font-weight: 500 !important;
    font-size: 0.88rem !important;
    padding: 8px 20px !important;
    transition: all 0.2s ease !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(59,130,246,0.18) !important;
    color: var(--tx) !important;
    font-weight: 600 !important;
    box-shadow: 0 1px 8px rgba(59,130,246,0.20) !important;
}
.stTabs [data-baseweb="tab-border"] { display: none !important; }
.stTabs [data-baseweb="tab-panel"] {
    background: transparent !important;
    padding-top: 24px !important;
}

/* ── INPUTS ────────────────────────────────────── */
.stTextArea textarea, .stTextInput input {
    background: rgba(8,18,48,0.70) !important;
    border: 1px solid var(--border-s) !important;
    border-radius: var(--r) !important;
    color: var(--tx) !important;
    font-family: var(--font) !important;
    font-size: 0.9rem !important;
    padding: 14px !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: var(--p) !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.12) !important;
    outline: none !important;
}
.stSelectbox [data-baseweb="select"] {
    background: rgba(8,18,48,0.70) !important;
    border: 1px solid var(--border-s) !important;
    border-radius: var(--r) !important;
}

/* ═══════════════════════════════════════════════════
   HERO SECTION — NeuraFlow-style deep blue with orb
═══════════════════════════════════════════════════ */
.hero-outer {
    position: relative;
    min-height: 640px;
    display: flex; flex-direction: column;
    align-items: center; justify-content: flex-start;
    text-align: center;
    padding: 80px 20px 60px;
    overflow: hidden;
}

/* The big center glow orb — signature element */
.hero-orb {
    position: absolute;
    top: -120px; left: 50%;
    transform: translateX(-50%);
    width: 700px; height: 700px;
    border-radius: 50%;
    background: radial-gradient(circle,
        rgba(59,130,246,0.28) 0%,
        rgba(99,102,241,0.16) 30%,
        rgba(139,92,246,0.08) 55%,
        transparent 72%);
    animation: orb-pulse 6s ease-in-out infinite;
    pointer-events: none; z-index: 0;
    filter: blur(2px);
}

/* Vertical light beam through orb center */
.hero-beam {
    position: absolute;
    top: 0; left: 50%; transform: translateX(-50%);
    width: 1px; height: 380px;
    background: linear-gradient(180deg,
        rgba(59,130,246,0.0) 0%,
        rgba(59,130,246,0.5) 35%,
        rgba(99,102,241,0.6) 55%,
        rgba(139,92,246,0.4) 72%,
        rgba(255,255,255,0.0) 100%);
    pointer-events: none; z-index: 0;
    filter: blur(0.5px);
}

/* Horizontal ring at orb equator */
.hero-ring {
    position: absolute;
    top: 260px; left: 50%; transform: translateX(-50%);
    width: 520px; height: 1px;
    background: linear-gradient(90deg,
        transparent 0%,
        rgba(59,130,246,0.20) 20%,
        rgba(99,102,241,0.35) 50%,
        rgba(59,130,246,0.20) 80%,
        transparent 100%);
    pointer-events: none; z-index: 0;
}

/* Floating particles */
.hero-particle {
    position: absolute;
    border-radius: 50%;
    animation: float var(--dur, 5s) ease-in-out infinite;
    animation-delay: var(--delay, 0s);
    pointer-events: none; z-index: 0;
}

.hero-live-badge {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(8,18,48,0.70);
    border: 1px solid rgba(59,130,246,0.30);
    backdrop-filter: var(--blur);
    border-radius: 100px;
    padding: 6px 18px;
    font-size: 0.74rem; font-weight: 600;
    letter-spacing: 0.06em; text-transform: uppercase;
    color: var(--p-light);
    margin-bottom: 32px;
    position: relative; z-index: 2;
    animation: fadeInDown 0.6s ease both;
}
.hero-live-dot {
    width: 6px; height: 6px; border-radius: 50%;
    background: var(--green);
    box-shadow: 0 0 8px rgba(16,185,129,0.8);
    animation: live-dot 1.8s ease-in-out infinite;
}

.hero-title {
    font-family: "Times New Roman", Times, serif;
    font-size: clamp(2.8rem, 6.5vw, 5.2rem);
    font-weight: 800;
    line-height: 1.06;
    letter-spacing: -0.035em;
    color: var(--tx);
    margin-bottom: 22px;
    position: relative; z-index: 2;
    animation: fadeInUp 0.65s 0.1s ease both;
}
.hero-title .grad {
    font-family: "Times New Roman", Times, serif;
    background: linear-gradient(135deg,
        #60A5FA 0%, #818CF8 35%, #C084FC 65%, #60A5FA 100%);
    background-size: 200% auto;
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 5s linear infinite;
}

.hero-sub {
    font-size: 1.08rem; color: var(--tx-m);
    max-width: 580px; margin: 0 auto 44px;
    line-height: 1.74; font-weight: 400;
    position: relative; z-index: 2;
    animation: fadeInUp 0.65s 0.18s ease both;
}

.hero-cta-row {
    display: flex; gap: 14px; justify-content: center; flex-wrap: wrap;
    position: relative; z-index: 2;
    animation: fadeInUp 0.65s 0.26s ease both;
    margin-bottom: 72px;
}
.btn-primary-v3 {
    display: inline-flex; align-items: center; gap: 8px;
    background: linear-gradient(135deg, var(--p), var(--p-dark));
    color: white; font-size: 0.93rem; font-weight: 600;
    padding: 13px 28px; border-radius: 10px; border: none;
    box-shadow: 0 4px 24px var(--p-glow);
    cursor: pointer;
    transition: all 0.22s cubic-bezier(0.34,1.56,0.64,1);
    text-decoration: none; letter-spacing: 0.01em;
}
.btn-primary-v3:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 40px var(--p-glow);
}
.btn-outline-v3 {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(59,130,246,0.08);
    border: 1px solid rgba(59,130,246,0.28);
    color: var(--p-light); font-size: 0.93rem; font-weight: 600;
    padding: 13px 28px; border-radius: 10px;
    cursor: pointer; transition: all 0.22s ease; text-decoration: none;
}
.btn-outline-v3:hover {
    background: rgba(59,130,246,0.14);
    border-color: rgba(59,130,246,0.50);
    transform: translateY(-2px);
}

/* ── HERO DASHBOARD PREVIEW PANEL ─────────────── */
.hero-dashboard-wrap {
    position: relative; z-index: 2;
    width: 100%; max-width: 900px;
    margin: 0 auto;
    animation: scaleIn 0.7s 0.36s ease both;
}
.hero-dashboard-frame {
    background: rgba(8,18,48,0.82);
    border: 1px solid rgba(59,130,246,0.18);
    border-radius: 18px;
    box-shadow:
        0 0 0 1px rgba(255,255,255,0.04),
        0 32px 80px rgba(0,0,0,0.70),
        0 0 60px rgba(59,130,246,0.12);
    backdrop-filter: var(--blur);
    overflow: hidden;
}
.hero-dash-topbar {
    display: flex; align-items: center; gap: 8px;
    padding: 14px 20px;
    border-bottom: 1px solid rgba(255,255,255,0.06);
    background: rgba(2,8,23,0.50);
}
.dash-dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }
.dash-dot.red   { background: #EF4444; box-shadow: 0 0 6px rgba(239,68,68,0.5); }
.dash-dot.yellow{ background: #F59E0B; box-shadow: 0 0 6px rgba(245,158,11,0.5); }
.dash-dot.green { background: #10B981; box-shadow: 0 0 6px rgba(16,185,129,0.5); }
.dash-topbar-title {
    flex: 1; text-align: center;
    font-size: 0.74rem; color: var(--tx-d); font-weight: 500; letter-spacing: 0.05em;
}
.hero-dash-body {
    display: grid; grid-template-columns: 200px 1fr;
    min-height: 280px;
}
.hero-dash-sidebar {
    border-right: 1px solid rgba(255,255,255,0.05);
    padding: 20px 14px;
    background: rgba(2,8,23,0.40);
}
.dash-sidebar-brand {
    display: flex; align-items: center; gap: 8px;
    margin-bottom: 24px;
}
.dash-sb-logo {
    width: 26px; height: 26px; border-radius: 7px;
    background: linear-gradient(135deg,var(--p),var(--v));
    display: flex; align-items: center; justify-content: center;
    font-size: 11px; font-weight: 800; color: #fff;
    font-family: var(--font-d);
    box-shadow: 0 0 12px var(--p-glow);
}
.dash-sb-name {
    font-size: 0.80rem; font-weight: 700; color: var(--tx);
    font-family: var(--font-d);
}
.dash-nav-item {
    display: flex; align-items: center; gap: 8px;
    padding: 7px 10px; border-radius: 7px;
    font-size: 0.78rem; color: var(--tx-m); margin-bottom: 2px;
    transition: all 0.15s;
}
.dash-nav-item.active {
    background: rgba(59,130,246,0.15);
    color: var(--p-light); border: 1px solid rgba(59,130,246,0.22);
}
.dash-nav-dot {
    width: 7px; height: 7px; border-radius: 50%;
    background: var(--tx-d);
}
.dash-nav-item.active .dash-nav-dot { background: var(--p-light); }
.hero-dash-main { padding: 24px; }
.dash-main-greeting {
    font-family: var(--font-d);
    font-size: 1.3rem; font-weight: 700; color: var(--tx);
    margin-bottom: 4px;
}
.dash-main-sub { font-size: 0.80rem; color: var(--tx-m); margin-bottom: 20px; }
.dash-kpi-row { display: grid; grid-template-columns: repeat(3,1fr); gap: 12px; }
.dash-mini-kpi {
    background: rgba(59,130,246,0.08);
    border: 1px solid rgba(59,130,246,0.14);
    border-radius: 10px; padding: 14px;
}
.dash-kpi-num {
    font-family: var(--font-d); font-size: 1.4rem; font-weight: 700;
    background: linear-gradient(135deg,var(--p-light),var(--s));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; line-height: 1; margin-bottom: 4px;
}
.dash-kpi-lbl { font-size: 0.68rem; color: var(--tx-d); text-transform: uppercase; letter-spacing: 0.07em; }
.dash-progress-row { margin-top: 16px; }
.dash-progress-lbl { display: flex; justify-content: space-between; margin-bottom: 5px; font-size: 0.72rem; color: var(--tx-m); }
.dash-progress-track { height: 5px; background: rgba(255,255,255,0.06); border-radius: 100px; overflow: hidden; }
.dash-progress-fill  { height: 100%; border-radius: 100px; background: linear-gradient(90deg,var(--p),var(--s)); }
.dash-floating-card {
    position: absolute;
    background: rgba(8,18,48,0.90);
    border: 1px solid rgba(59,130,246,0.22);
    border-radius: 12px; padding: 14px 16px;
    backdrop-filter: var(--blur);
    box-shadow: 0 12px 40px rgba(0,0,0,0.50),0 0 20px rgba(59,130,246,0.10);
    animation: float 5s ease-in-out infinite;
}
.dfc-label { font-size: 0.65rem; color: var(--tx-d); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 5px; }
.dfc-value { font-family: var(--font-d); font-size: 1.0rem; font-weight: 700; color: var(--tx); }
.dfc-sub   { font-size: 0.70rem; color: var(--tx-m); margin-top: 2px; }

/* ── STATS STRIP ────────────────────────────────── */
.stats-strip {
    display: grid; grid-template-columns: repeat(4,1fr);
    gap: 1px; background: rgba(59,130,246,0.10);
    border: 1px solid rgba(59,130,246,0.12);
    border-radius: var(--r-lg); overflow: hidden;
    margin: 64px 0 0;
}
.stat-cell {
    background: rgba(2,8,23,0.82);
    padding: 28px 20px; text-align: center;
    transition: background 0.2s;
    backdrop-filter: blur(12px);
}
.stat-cell:hover { background: rgba(59,130,246,0.06); }
.stat-val {
    font-family: var(--font-d); font-size: clamp(1.7rem,3vw,2.5rem);
    font-weight: 700;
    background: linear-gradient(135deg,var(--p-light),var(--s));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1; margin-bottom: 7px;
}
.stat-lbl { font-size: 0.76rem; color: var(--tx-d); text-transform: uppercase; letter-spacing: 0.08em; font-weight: 500; }

/* ── SECTION STRUCTURE ──────────────────────────── */
.section-divider {
    border: none; border-top: 1px solid rgba(59,130,246,0.07);
    margin: 72px 0;
}
.section-wrap { text-align: center; margin-bottom: 52px; }
.section-eyebrow {
    display: inline-block;
    font-size: 0.70rem; font-weight: 700; letter-spacing: 0.12em;
    text-transform: uppercase; color: var(--p-light);
    background: rgba(59,130,246,0.10);
    border: 1px solid rgba(59,130,246,0.22);
    padding: 5px 16px; border-radius: 100px; margin-bottom: 16px;
}
.section-title {
    font-family: var(--font-d);
    font-size: clamp(1.8rem,4vw,2.8rem);
    font-weight: 700; letter-spacing: -0.025em;
    color: var(--tx); line-height: 1.16; margin-bottom: 14px;
}
.grad-text {
    background: linear-gradient(135deg,var(--p-light) 0%,var(--s) 100%);
    background-size: 200% auto;
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; animation: shimmer 5s linear infinite;
}
.section-sub {
    font-size: 1rem; color: var(--tx-m);
    max-width: 560px; margin: 0 auto; line-height: 1.7;
}

/* ── GLASS CARD — premium with animated border ─── */
.glass-card {
    background: var(--card);
    border: 1px solid var(--border-s);
    border-radius: var(--r-lg); padding: 22px;
    backdrop-filter: var(--blur);
    transition: border-color 0.2s, box-shadow 0.2s;
}
.glass-card:hover { border-color: var(--border); box-shadow: 0 12px 40px rgba(0,0,0,0.50); }

/* Animated border card — signature premium card */
.glow-card {
    position: relative;
    background: rgba(8,18,48,0.72);
    border-radius: var(--r-lg);
    padding: 28px 26px; height: 100%;
    overflow: hidden; isolation: isolate;
    border: 1px solid rgba(59,130,246,0.10);
    transition: transform 0.3s cubic-bezier(0.34,1.56,0.64,1), box-shadow 0.3s ease;
}
.glow-card::before {
    content: ''; position: absolute; inset: 0;
    border-radius: var(--r-lg);
    border: 1px solid rgba(59,130,246,0.10);
    pointer-events: none;
}
/* Flowing border on hover */
.glow-card::after {
    content: ''; position: absolute; inset: -1.5px;
    border-radius: calc(var(--r-lg) + 1.5px);
    background: conic-gradient(from 0deg at 50% 50%,
        var(--p) 0%, var(--s) 25%, var(--v) 50%, var(--p) 75%, var(--s) 100%);
    -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: xor; mask-composite: exclude;
    padding: 1.5px; opacity: 0;
    transition: opacity 0.4s ease;
    z-index: -1;
    animation: border-rotate 3s linear infinite;
}
@property --angle { syntax: '<angle>'; initial-value: 0deg; inherits: false; }
.glow-card:hover::after { opacity: 1; }
.glow-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 20px 60px rgba(0,0,0,0.55), 0 0 40px rgba(59,130,246,0.08);
    border-color: rgba(59,130,246,0.20);
}
.glow-card .top-line {
    position: absolute; top: 0; left: 0; right: 0; height: 1.5px;
    background: linear-gradient(90deg,transparent,var(--p),var(--s),transparent);
    opacity: 0.5; transition: opacity 0.3s; border-radius: var(--r-lg) var(--r-lg) 0 0;
}
.glow-card:hover .top-line { opacity: 1; }

/* ── PROBLEM CARDS ──────────────────────────────── */
.problem-card {
    background: rgba(8,18,48,0.72);
    border: 1px solid var(--border-s);
    border-radius: var(--r-lg);
    padding: 26px 22px; height: 100%;
    transition: all 0.30s cubic-bezier(0.34,1.56,0.64,1);
    position: relative; overflow: hidden;
}
.problem-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 18px 52px rgba(0,0,0,0.50);
}
.problem-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
    border-radius: var(--r-lg) var(--r-lg) 0 0;
}
.problem-card.red::before    { background: linear-gradient(90deg, #EF4444, transparent); }
.problem-card.yellow::before { background: linear-gradient(90deg, #F59E0B, transparent); }
.problem-card.purple::before { background: linear-gradient(90deg, #8B5CF6, transparent); }
.problem-card.cyan::before   { background: linear-gradient(90deg, #06B6D4, transparent); }

.prob-tag { display: inline-block; font-size: 0.62rem; font-weight: 700; letter-spacing: 0.10em; text-transform: uppercase; padding: 3px 10px; border-radius: 4px; margin-bottom: 14px; }
.prob-tag-red    { background: rgba(239,68,68,0.12);   border: 1px solid rgba(239,68,68,0.25);   color: #FCA5A5; }
.prob-tag-yellow { background: rgba(245,158,11,0.12);  border: 1px solid rgba(245,158,11,0.25);  color: #FDE68A; }
.prob-tag-purple { background: rgba(139,92,246,0.12);  border: 1px solid rgba(139,92,246,0.25);  color: #C4B5FD; }
.prob-tag-cyan   { background: rgba(6,182,212,0.10);   border: 1px solid rgba(6,182,212,0.22);   color: #67E8F9; }
.prob-title { font-family: var(--font-d); font-size: 0.9rem; font-weight: 700; color: var(--tx); margin-bottom: 8px; }
.prob-desc  { font-size: 0.81rem; color: var(--tx-m); line-height: 1.62; margin-bottom: 14px; }
.prob-stat  { font-family: var(--font-d); font-size: 2.2rem; font-weight: 700; line-height: 1; }
.prob-stat-red    { color: #FCA5A5; }
.prob-stat-yellow { color: #FDE68A; }
.prob-stat-purple { color: #C4B5FD; }
.prob-stat-cyan   { color: #67E8F9; }

/* ── WHY MATTERS BANNER ─────────────────────────── */
.why-matters {
    background: rgba(59,130,246,0.06);
    border: 1px solid rgba(59,130,246,0.15);
    border-radius: var(--r-lg); padding: 22px 28px;
    display: flex; align-items: center; justify-content: space-between;
    gap: 20px; flex-wrap: wrap; margin-top: 28px;
}
.why-matters-title { font-weight: 700; font-size: 0.95rem; color: var(--tx); margin-bottom: 5px; }
.why-matters-desc  { font-size: 0.84rem; color: var(--tx-m); line-height: 1.62; max-width: 580px; }
.why-matters-tags  { display: flex; gap: 8px; flex-wrap: wrap; flex-shrink: 0; }
.wm-tag { font-size: 0.74rem; font-weight: 600; padding: 5px 14px; border-radius: 100px; }
.wm-tag-cyan   { background: rgba(6,182,212,0.10);  border: 1px solid rgba(6,182,212,0.22);  color: #67E8F9; }
.wm-tag-purple { background: rgba(139,92,246,0.12); border: 1px solid rgba(139,92,246,0.25); color: #C4B5FD; }
.wm-tag-green  { background: rgba(16,185,129,0.10); border: 1px solid rgba(16,185,129,0.22); color: #6EE7B7; }

/* ── FEATURE CARDS (3 col) ──────────────────────── */
.feature-card {
    background: rgba(8,18,48,0.72);
    border: 1px solid rgba(59,130,246,0.10);
    border-radius: var(--r-xl); padding: 34px 30px;
    height: 100%; position: relative; overflow: hidden;
    transition: all 0.3s cubic-bezier(0.34,1.56,0.64,1);
    isolation: isolate;
}
.feature-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 1.5px;
    background: linear-gradient(90deg,transparent,var(--p),var(--s),transparent);
    opacity: 0.45; transition: opacity 0.3s;
    border-radius: var(--r-xl) var(--r-xl) 0 0;
}
.feature-card:hover::before { opacity: 1; }
.feature-card:hover {
    border-color: rgba(59,130,246,0.26);
    transform: translateY(-7px);
    box-shadow: 0 22px 64px rgba(0,0,0,0.55), 0 0 40px rgba(59,130,246,0.07);
}
.feature-card::after {
    content: ''; position: absolute; inset: -1.5px;
    border-radius: calc(var(--r-xl) + 1.5px);
    background: conic-gradient(from 0deg at 50% 50%,
        var(--p) 0%, var(--s) 30%, var(--v) 60%, var(--p) 100%);
    -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: xor; mask-composite: exclude;
    padding: 1.5px; opacity: 0;
    transition: opacity 0.4s ease; z-index: -1;
    animation: border-rotate 3s linear infinite;
}
.feature-card:hover::after { opacity: 1; }

.fc-icon-wrap {
    width: 50px; height: 50px; border-radius: 14px;
    background: rgba(59,130,246,0.12);
    border: 1px solid rgba(59,130,246,0.22);
    display: flex; align-items: center; justify-content: center;
    margin-bottom: 22px;
    box-shadow: 0 0 20px rgba(59,130,246,0.10);
}
.fc-label {
    font-size: 0.64rem; font-weight: 700; letter-spacing: 0.1em;
    text-transform: uppercase; color: var(--p-light);
    background: rgba(59,130,246,0.10); border: 1px solid rgba(59,130,246,0.22);
    padding: 4px 10px; border-radius: 4px; display: inline-block; margin-bottom: 16px;
}
.fc-title {
    font-family: var(--font-d); font-size: 1.22rem; font-weight: 700;
    color: var(--tx); margin-bottom: 10px; letter-spacing: -0.01em;
}
.fc-sub { font-size: 0.84rem; color: var(--tx-m); margin-bottom: 24px; line-height: 1.68; }
.fc-list { list-style: none; padding: 0; margin: 0 0 24px; }
.fc-item {
    display: flex; align-items: center; gap: 10px;
    padding: 9px 0; border-bottom: 1px solid rgba(255,255,255,0.04);
    font-size: 0.84rem; color: var(--tx-m);
}
.fc-item:last-child { border-bottom: none; }
.fc-check {
    width: 18px; height: 18px;
    background: rgba(16,185,129,0.12);
    border: 1px solid rgba(16,185,129,0.22);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.65rem; color: var(--green); flex-shrink: 0;
}
.integration-bar {
    background: rgba(59,130,246,0.07); border: 1px solid rgba(59,130,246,0.15);
    border-radius: var(--r); padding: 16px 24px;
    display: flex; align-items: center; justify-content: space-between;
    gap: 12px; margin-top: 18px; flex-wrap: wrap;
}
.ib-title { font-weight: 700; font-size: 0.88rem; color: var(--tx); }
.ib-desc  { font-size: 0.78rem; color: var(--tx-m); }
.ib-link  { font-size: 0.8rem; color: var(--p-light); font-weight: 600; cursor: pointer; white-space: nowrap; }

/* ── STEP CARDS ─────────────────────────────────── */
.step-card {
    background: rgba(8,18,48,0.72);
    border: 1px solid var(--border-s);
    border-radius: var(--r); padding: 22px 18px; height: 100%;
    transition: all 0.28s cubic-bezier(0.34,1.56,0.64,1);
}
.step-card:hover {
    border-color: rgba(59,130,246,0.28);
    transform: translateY(-4px);
    box-shadow: 0 12px 40px rgba(0,0,0,0.45);
}
.step-num-badge {
    display: inline-block; font-size: 0.60rem; font-weight: 700;
    letter-spacing: 0.10em; text-transform: uppercase; color: var(--s);
    background: rgba(6,182,212,0.10); border: 1px solid rgba(6,182,212,0.22);
    padding: 3px 9px; border-radius: 4px; margin-bottom: 14px;
}
.step-title {
    font-family: var(--font-d); font-size: 0.88rem; font-weight: 700;
    color: var(--tx); margin-bottom: 8px; line-height: 1.3;
}
.step-desc { font-size: 0.79rem; color: var(--tx-m); line-height: 1.62; }

/* ── WHY / AGENT CARDS ──────────────────────────── */
.why-card {
    background: rgba(8,18,48,0.72);
    border: 1px solid var(--border-s);
    border-radius: var(--r); padding: 22px 20px; height: 100%;
    transition: all 0.28s cubic-bezier(0.34,1.56,0.64,1);
}
.why-card:hover {
    border-color: rgba(59,130,246,0.28);
    transform: translateY(-4px);
    box-shadow: 0 12px 40px rgba(0,0,0,0.45);
}
.wc-index {
    font-family: var(--font-d); font-size: 0.64rem; font-weight: 700;
    letter-spacing: 0.10em; text-transform: uppercase; color: var(--p-light);
    margin-bottom: 12px;
    background: rgba(59,130,246,0.10); border: 1px solid rgba(59,130,246,0.22);
    display: inline-block; padding: 3px 8px; border-radius: 4px;
}
.wc-title { font-weight: 700; font-size: 0.93rem; color: var(--tx); margin-bottom: 7px; }
.wc-desc  { font-size: 0.81rem; color: var(--tx-m); line-height: 1.62; }

.kpi-card {
    background: rgba(8,18,48,0.72); border: 1px solid var(--border-s);
    border-radius: var(--r); padding: 28px 18px; text-align: center; transition: all 0.3s;
}
.kpi-card:hover { border-color: var(--border); transform: translateY(-3px); box-shadow: 0 12px 40px rgba(59,130,246,0.12); }
.kpi-val {
    font-family: var(--font-d); font-size: clamp(1.8rem,3.5vw,2.6rem); font-weight: 700;
    background: linear-gradient(135deg,var(--p-light),var(--s));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; line-height: 1; margin-bottom: 8px;
}
.kpi-lbl { font-size: 0.80rem; color: var(--tx-m); font-weight: 500; letter-spacing: 0.03em; }

/* ── TEAM CARDS ─────────────────────────────────── */
.team-section-title {
    font-family: var(--font-d);
    font-size: clamp(1.8rem,4vw,2.4rem); font-weight: 700;
    color: var(--tx); text-align: center; margin-bottom: 10px; letter-spacing: -0.025em;
}
.team-section-sub {
    text-align: center; color: var(--tx-m); font-size: 0.93rem;
    margin-bottom: 40px; line-height: 1.62;
}
.team-card {
    background: rgba(8,18,48,0.72);
    border: 1px solid var(--border-s);
    border-radius: var(--r-xl); padding: 28px 24px; height: 100%;
    position: relative; overflow: hidden;
    transition: all 0.3s cubic-bezier(0.34,1.56,0.64,1);
}
.team-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 1.5px;
    background: linear-gradient(90deg,var(--p),var(--s)); opacity: 0.8;
}
.team-card:hover {
    border-color: rgba(59,130,246,0.30);
    transform: translateY(-6px);
    box-shadow: 0 18px 56px rgba(0,0,0,0.55), 0 0 0 1px rgba(59,130,246,0.14);
}
.tc-header   { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 18px; }
.tc-avatar {
    width: 54px; height: 54px;
    background: linear-gradient(135deg,rgba(59,130,246,0.22),rgba(6,182,212,0.12));
    border: 1.5px solid rgba(59,130,246,0.30); border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-family: var(--font-d); font-size: 1.05rem; font-weight: 700; color: var(--p-light);
}
.tc-social { display: flex; gap: 6px; padding-top: 2px; }
.tc-social-link {
    width: 28px; height: 28px;
    background: rgba(255,255,255,0.04); border: 1px solid var(--border-s);
    border-radius: 7px; display: flex; align-items: center; justify-content: center;
    font-size: 0.66rem; font-weight: 700; color: var(--tx-m);
    text-decoration: none; transition: all 0.2s;
}
.tc-social-link:hover { background: rgba(59,130,246,0.15); color: var(--p-light); border-color: rgba(59,130,246,0.30); }
.tc-name  { font-family: var(--font-d); font-size: 1rem; font-weight: 700; color: var(--tx); margin-bottom: 3px; }
.tc-role  { font-size: 0.70rem; color: var(--p-light); font-weight: 600; text-transform: uppercase; letter-spacing: 0.07em; margin-bottom: 14px; }
.tc-resp-title { font-size: 0.66rem; font-weight: 600; color: var(--tx-d); text-transform: uppercase; letter-spacing: 0.07em; margin-bottom: 7px; }
.tc-resp-list { list-style: none; padding: 0; margin: 0 0 14px; }
.tc-resp-item {
    font-size: 0.79rem; color: var(--tx-m); padding: 4px 0;
    border-bottom: 1px solid rgba(255,255,255,0.03);
    display: flex; align-items: flex-start; gap: 7px;
    line-height: 1.5;
}
.tc-resp-item:last-child { border-bottom: none; }
.tc-resp-dot { width: 4px; height: 4px; border-radius: 50%; background: var(--p); flex-shrink: 0; margin-top: 7px; }
.tc-badge-row { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 12px; }
.tc-badge {
    font-size: 0.67rem; font-weight: 600; padding: 3px 9px; border-radius: 4px;
    background: rgba(59,130,246,0.10); border: 1px solid rgba(59,130,246,0.22); color: var(--p-light);
}
.tc-badge-lead {
    background: rgba(245,158,11,0.10); border: 1px solid rgba(245,158,11,0.25); color: var(--yellow);
}

/* ── FOOTER ─────────────────────────────────────── */
.footer-wrap {
    border-top: 1px solid rgba(59,130,246,0.09);
    padding: 52px 0 0;
    margin: 72px -36px -100px;
    padding-left: 36px; padding-right: 36px;
}
.footer-brand-name {
    font-family: var(--font-d); font-size: 1.1rem; font-weight: 700;
    background: linear-gradient(135deg,var(--p-light),var(--s));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    margin-bottom: 10px; letter-spacing: -0.01em;
}
.footer-brand-desc { font-size: 0.83rem; color: rgba(255,255,255,0.48); line-height: 1.7; max-width: 230px; margin-bottom: 16px; }
.footer-contact { font-size: 0.79rem; color: rgba(255,255,255,0.38); line-height: 2.1; }
.footer-heading { font-size: 0.70rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.10em; color: rgba(255,255,255,0.78); margin-bottom: 18px; }
.footer-link-item { font-size: 0.83rem; color: rgba(255,255,255,0.48); margin-bottom: 10px; cursor: pointer; transition: color 0.2s; }
.footer-link-item:hover { color: rgba(255,255,255,0.90); }
.footer-bottom {
    border-top: 1px solid rgba(255,255,255,0.05);
    margin: 32px -36px 0; padding: 18px 36px;
    display: flex; justify-content: space-between; align-items: center;
    flex-wrap: wrap; gap: 8px; background: rgba(0,0,0,0.20);
}
.footer-copy { font-size: 0.76rem; color: rgba(255,255,255,0.32); }
.footer-team { font-size: 0.79rem; color: var(--p-light); font-weight: 600; }

/* ── DETECTION / RESULT COMPONENTS ─────────────── */
.verdict-fake {
    background: rgba(239,68,68,0.09); border: 1.5px solid rgba(239,68,68,0.35);
    border-radius: var(--r); padding: 18px 22px;
    display: flex; align-items: center; gap: 14px;
    font-family: var(--font-d); font-size: 1.1rem; font-weight: 700; color: #FCA5A5;
}
.verdict-real {
    background: rgba(16,185,129,0.09); border: 1.5px solid rgba(16,185,129,0.35);
    border-radius: var(--r); padding: 18px 22px;
    display: flex; align-items: center; gap: 14px;
    font-family: var(--font-d); font-size: 1.1rem; font-weight: 700; color: var(--green);
}
.verdict-uncertain {
    background: rgba(245,158,11,0.09); border: 1.5px solid rgba(245,158,11,0.35);
    border-radius: var(--r); padding: 18px 22px;
    display: flex; align-items: center; gap: 14px;
    font-family: var(--font-d); font-size: 1.1rem; font-weight: 700; color: var(--yellow);
}
.verdict-icon { font-size: 1.8rem; flex-shrink: 0; }
.verdict-sub  { font-size: 0.68rem; font-weight: 600; letter-spacing: 0.10em; opacity: 0.6; margin-bottom: 3px; text-transform: uppercase; }

.score-bar-wrap  { margin-bottom: 13px; }
.score-bar-hdr   { display: flex; justify-content: space-between; margin-bottom: 5px; }
.score-bar-lbl   { font-size: 0.83rem; color: var(--tx-m); font-weight: 500; }
.score-bar-num   { font-size: 0.83rem; font-weight: 700; }
.score-bar-track { height: 7px; background: rgba(255,255,255,0.05); border-radius: 100px; overflow: hidden; }
.score-bar-fill  { height: 100%; border-radius: 100px; }

.flag-item {
    display: flex; align-items: flex-start; gap: 10px;
    padding: 9px 14px;
    background: rgba(239,68,68,0.06); border-left: 2px solid var(--red);
    border-radius: 0 7px 7px 0; margin-bottom: 7px;
    font-size: 0.86rem; color: var(--tx-m); line-height: 1.5;
}
.finding-item {
    display: flex; align-items: flex-start; gap: 10px;
    padding: 9px 14px;
    background: rgba(245,158,11,0.06); border-left: 2px solid var(--yellow);
    border-radius: 0 7px 7px 0; margin-bottom: 7px;
    font-size: 0.86rem; color: var(--tx-m); line-height: 1.5;
}
.meta-item {
    padding: 8px 14px;
    background: rgba(59,130,246,0.06); border-left: 2px solid var(--p);
    border-radius: 0 7px 7px 0; margin-bottom: 7px;
    font-size: 0.86rem; color: var(--tx-m);
}
.ai-box {
    background: rgba(59,130,246,0.06); border: 1px solid rgba(59,130,246,0.16);
    border-radius: var(--r); padding: 18px 22px;
    font-size: 0.9rem; line-height: 1.72; color: var(--tx-m);
}
.ai-box-lbl {
    font-size: 0.68rem; font-weight: 700; letter-spacing: 0.10em;
    text-transform: uppercase; color: var(--p-light); margin-bottom: 9px;
}
.section-hdr {
    font-family: var(--font-d); font-size: 1.05rem; font-weight: 700;
    color: var(--tx); margin: 18px 0 12px; display: flex; align-items: center; gap: 8px;
}

/* ── DASHBOARD ──────────────────────────────────── */
.dash-kpi {
    background: rgba(8,18,48,0.72); border: 1px solid var(--border-s);
    border-radius: var(--r); padding: 22px 18px; text-align: center; transition: all 0.3s;
}
.dash-kpi:hover { border-color: var(--border); transform: translateY(-3px); box-shadow: 0 12px 40px rgba(0,0,0,0.45); }
.dash-kpi-val { font-family: var(--font-d); font-size: 2.2rem; font-weight: 700; line-height: 1; margin-bottom: 6px; }
.dash-kpi-lbl { font-size: 0.74rem; color: var(--tx-m); text-transform: uppercase; letter-spacing: 0.07em; font-weight: 500; }

/* ── ABOUT ──────────────────────────────────────── */
.about-hero {
    background: rgba(59,130,246,0.07); border: 1px solid rgba(59,130,246,0.16);
    border-radius: var(--r-xl); padding: 36px 32px; margin-bottom: 24px;
}
.roadmap-item {
    background: rgba(8,18,48,0.72); border: 1px solid var(--border-s); border-radius: var(--r);
    padding: 18px 22px; margin-bottom: 8px;
    display: flex; align-items: flex-start; gap: 14px; transition: all 0.2s;
}
.roadmap-item:hover { border-color: var(--border); }
.roadmap-dot { width: 9px; height: 9px; border-radius: 50%; flex-shrink: 0; margin-top: 5px; }
.roadmap-done    { background: var(--green); }
.roadmap-current { background: var(--p-light); }
.roadmap-future  { background: var(--tx-d); }
.roadmap-title   { font-weight: 700; font-size: 0.9rem; color: var(--tx); margin-bottom: 3px; }
.roadmap-desc    { font-size: 0.81rem; color: var(--tx-m); }
.tech-badge {
    display: inline-block;
    background: rgba(59,130,246,0.10); border: 1px solid rgba(59,130,246,0.22);
    color: var(--p-light); padding: 4px 10px; border-radius: 4px;
    font-size: 0.75rem; font-weight: 600; margin: 3px;
}
.info-card {
    background: rgba(8,18,48,0.72); border: 1px solid var(--border-s);
    border-radius: var(--r); padding: 20px 22px; transition: all 0.3s;
}
.info-card:hover { border-color: var(--border); transform: translateY(-3px); }
.info-card-title { font-weight: 700; font-size: 0.93rem; color: var(--tx); margin-bottom: 6px; }
.info-card-desc  { font-size: 0.82rem; color: var(--tx-m); line-height: 1.55; }

/* ── AGENT PIPELINE ─────────────────────────────── */
.agent-pipeline {
    display: flex; gap: 0; align-items: stretch;
    background: rgba(8,18,48,0.72); border: 1px solid var(--border-s);
    border-radius: var(--r); overflow: hidden; margin: 16px 0;
}
.agent-step {
    flex: 1; padding: 14px 10px; text-align: center;
    border-right: 1px solid var(--border-s); position: relative; transition: background 0.2s;
}
.agent-step:last-child { border-right: none; }
.agent-step.active { background: rgba(59,130,246,0.12); }
.agent-step-num  { font-size: 0.62rem; font-weight: 700; letter-spacing: 0.10em; text-transform: uppercase; color: var(--p-light); margin-bottom: 5px; }
.agent-step-name { font-size: 0.76rem; font-weight: 600; color: var(--tx); line-height: 1.3; }
.agent-step-status { font-size: 0.68rem; color: var(--green); margin-top: 4px; }

/* ── CLAIMS / REASONING ─────────────────────────── */
.claim-card {
    background: rgba(8,18,48,0.72); border: 1px solid var(--border-s);
    border-radius: var(--r); padding: 16px 18px; margin-bottom: 10px; transition: all 0.2s;
}
.claim-card:hover { border-color: var(--border); }
.claim-verdict-badge {
    display: inline-block; font-size: 0.65rem; font-weight: 700;
    letter-spacing: 0.09em; text-transform: uppercase;
    padding: 3px 10px; border-radius: 4px; margin-bottom: 10px;
}
.claim-supported    { color: var(--green);   background: rgba(16,185,129,0.12); border: 1px solid rgba(16,185,129,0.25); }
.claim-contradicted { color: var(--red);     background: rgba(239,68,68,0.12);  border: 1px solid rgba(239,68,68,0.25);  }
.claim-unverified   { color: var(--yellow);  background: rgba(245,158,11,0.12); border: 1px solid rgba(245,158,11,0.25); }
.claim-partial      { color: var(--s);       background: rgba(6,182,212,0.10);  border: 1px solid rgba(6,182,212,0.22);  }
.claim-text      { font-size: 0.88rem; color: var(--tx); margin-bottom: 8px; font-weight: 500; line-height: 1.5; }
.claim-reasoning { font-size: 0.81rem; color: var(--tx-m); line-height: 1.55; }
.claim-conf      { font-size: 0.76rem; color: var(--tx-d); margin-top: 6px; }

.reasoning-chain {
    background: rgba(6,182,212,0.04); border: 1px solid rgba(6,182,212,0.12);
    border-radius: var(--r); padding: 18px 20px;
}
.reasoning-step {
    display: flex; gap: 14px; align-items: flex-start;
    padding: 9px 0; border-bottom: 1px solid rgba(255,255,255,0.04);
    font-size: 0.85rem; color: var(--tx-m); line-height: 1.55;
}
.reasoning-step:last-child { border-bottom: none; }
.reasoning-num {
    width: 22px; height: 22px; border-radius: 50%;
    background: rgba(59,130,246,0.18); border: 1px solid rgba(59,130,246,0.30);
    font-size: 0.68rem; font-weight: 700; color: var(--p-light);
    display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}

/* ── LINGUISTIC GRID ────────────────────────────── */
.ling-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 10px; margin: 14px 0; }
.ling-cell {
    background: rgba(8,18,48,0.72); border: 1px solid var(--border-s);
    border-radius: var(--r-sm); padding: 14px 12px; text-align: center; transition: all 0.2s;
}
.ling-cell:hover { border-color: var(--border); }
.ling-val   { font-family: var(--font-d); font-size: 1.5rem; font-weight: 700; line-height: 1; margin-bottom: 4px; }
.ling-label { font-size: 0.70rem; color: var(--tx-d); text-transform: uppercase; letter-spacing: 0.07em; }

/* ── DOCUMENT VERIFY ────────────────────────────── */
.doc-type-badge {
    display: inline-block; font-size: 0.68rem; font-weight: 700;
    letter-spacing: 0.10em; text-transform: uppercase;
    padding: 4px 12px; border-radius: 4px; margin-bottom: 14px;
    background: rgba(6,182,212,0.10); border: 1px solid rgba(6,182,212,0.25); color: var(--s);
}
.template-field-row {
    display: flex; align-items: center; gap: 10px;
    padding: 7px 0; border-bottom: 1px solid var(--border-s); font-size: 0.84rem;
}
.template-field-row:last-child { border-bottom: none; }
.field-found   { color: var(--green); }
.field-missing { color: var(--red); }
.field-name    { color: var(--tx-m); flex: 1; }

/* ── FEEDBACK ───────────────────────────────────── */
.feedback-panel {
    background: rgba(16,185,129,0.04); border: 1px solid rgba(16,185,129,0.15);
    border-radius: var(--r); padding: 18px 22px; margin-top: 18px;
}
.feedback-title { font-size: 0.85rem; font-weight: 700; color: var(--tx); margin-bottom: 12px; display: flex; align-items: center; gap: 8px; }
.learning-bar  { height: 4px; background: rgba(255,255,255,0.05); border-radius: 100px; overflow: hidden; margin-top: 6px; }
.learning-fill { height: 100%; background: linear-gradient(90deg,var(--green),var(--s)); border-radius: 100px; }

/* ── EVIDENCE ───────────────────────────────────── */
.evidence-panel { background: rgba(6,182,212,0.04); border: 1px solid rgba(6,182,212,0.12); border-radius: var(--r); padding: 16px 18px; margin-top: 10px; }
.evidence-item { padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.04); font-size: 0.83rem; color: var(--tx-m); line-height: 1.55; }
.evidence-item:last-child { border-bottom: none; }
.evidence-source { display: inline-block; font-size: 0.66rem; font-weight: 700; letter-spacing: 0.07em; text-transform: uppercase; color: var(--s); margin-right: 8px; }
.evidence-title  { font-weight: 600; color: var(--tx); font-size: 0.85rem; }

/* ── FORENSIC PANEL ─────────────────────────────── */
.forensic-panel { background: rgba(8,18,48,0.72); border: 1px solid var(--border-s); border-radius: var(--r); padding: 0; overflow: hidden; }
.forensic-row { display: flex; align-items: center; justify-content: space-between; padding: 12px 16px; border-bottom: 1px solid var(--border-s); }
.forensic-row:last-child { border-bottom: none; }
.forensic-label { font-size: 0.83rem; color: var(--tx-m); font-weight: 500; }
.forensic-val   { font-size: 0.83rem; font-weight: 700; }
.forensic-score-chip { font-size: 0.70rem; font-weight: 700; padding: 3px 10px; border-radius: 100px; letter-spacing: 0.04em; }
.chip-low    { background: rgba(16,185,129,0.12); color: var(--green); }
.chip-medium { background: rgba(245,158,11,0.12); color: var(--yellow); }
.chip-high   { background: rgba(239,68,68,0.12);  color: var(--red); }

/* ── ANALYTICS ──────────────────────────────────── */
.stat-trend { font-size: 0.72rem; font-weight: 600; margin-top: 4px; }
.trend-up   { color: var(--green); }
.trend-down { color: var(--red); }
.trend-flat { color: var(--tx-d); }

/* ── SECTION LABEL (legacy compat) ─────────────── */
.section-label {
    display: inline-block; font-size: 0.70rem; font-weight: 700; letter-spacing: 0.12em;
    text-transform: uppercase; color: var(--p-light);
    background: rgba(59,130,246,0.10); border: 1px solid rgba(59,130,246,0.22);
    padding: 5px 16px; border-radius: 100px; margin-bottom: 16px;
}
.section-subtitle { font-size: 1rem; color: var(--tx-m); max-width: 560px; margin: 0 auto; line-height: 1.7; }

/* ── ANIMATIONS ─────────────────────────────────── */
.fade-in   { animation: fadeInUp 0.55s ease both; }
.fade-in-2 { animation: fadeInUp 0.55s 0.10s ease both; }
.fade-in-3 { animation: fadeInUp 0.55s 0.20s ease both; }

/* ── PROCESSING ─────────────────────────────────── */
.processing-wrap { background: rgba(8,18,48,0.72); border: 1px solid var(--border-s); border-radius: var(--r-lg); padding: 32px 28px; text-align: center; }
.processing-spinner { width: 48px; height: 48px; border-radius: 50%; border: 2px solid rgba(59,130,246,0.20); border-top: 2px solid var(--p); animation: spin 0.8s linear infinite; margin: 0 auto 16px; }
.processing-stage { font-size: 0.82rem; color: var(--p-light); font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; }

/* ── SCORE RINGS ────────────────────────────────── */
.score-ring-val { font-family: var(--font-d); font-size: 1.6rem; font-weight: 700; background: linear-gradient(135deg,var(--p-light),var(--s)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.score-ring-lbl { font-size: 0.72rem; color: var(--tx-d); text-transform: uppercase; letter-spacing: 0.07em; }

@media (max-width: 768px) {
    .block-container { padding: 0 16px 80px !important; }
    .footer-bottom { flex-direction: column; text-align: center; }
}

/* ── STATUS DOT (hero dash sub-line) ─────────────── */
.status-dot {
    display: inline-block;
    width: 6px; height: 6px; border-radius: 50%;
    background: var(--green);
    box-shadow: 0 0 6px rgba(16,185,129,.7);
    animation: live-dot 2s ease-in-out infinite;
    flex-shrink: 0;
}
.dash-main-sub {
    font-size: .78rem; color: var(--tx-m);
    margin-bottom: 20px;
    display: flex; align-items: center; gap: 7px;
}
.dash-progress-lbl {
    display: flex; justify-content: space-between;
    margin-bottom: 5px;
}
.dash-progress-lbl span { font-size: .70rem; color: var(--tx-m); }

</style>
"""
