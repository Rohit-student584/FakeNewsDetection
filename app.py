import streamlit as st
import pickle
from nltk.corpus import stopwords
import string
import nltk

# ============================================================
# PAGE CONFIGURATION (UI)
# ============================================================
st.set_page_config(
    page_title="NewsGuard AI | Fake News Detection System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# BACKEND (LOCKED - DO NOT MODIFY)
# ============================================================
nltk.download('stopwords')
model=pickle.load(open('model.pkl','rb'))
tdik=pickle.load(open('tdik.pkl','rb'))

def remove_number(txt):
    txt=txt.lower()
    news=""
    for i in txt:
        if not i.isdigit():
            news+=i
    return news

def remove_punch(txt):
  return txt.translate(str.maketrans('', '', string.punctuation))

stop_words=set(stopwords.words('english'))

def remove_stopwords(txt):
    words=txt.split()
    cleaned=[]
    for i in words:
        if i not in stop_words:
            cleaned.append(i)
    return " ".join(cleaned)

# ============================================================
# EXAMPLE INPUTS (UI - only populate the input field)
# ============================================================
REAL_EXAMPLE = (
    "The World Health Organization said on Tuesday that it is continuing to monitor the spread of "
    "infectious diseases globally and emphasized the importance of vaccination, early detection, and "
    "international cooperation. Officials stated that further updates would be provided as more data "
    "becomes available."
)

FAKE_EXAMPLE = (
    "BREAKING: Scientists have confirmed that a common kitchen spice can completely cure all diseases "
    "within 24 hours. Health authorities are reportedly hiding this miracle discovery to protect "
    "pharmaceutical profits. Experts urge everyone to share this information immediately before it is "
    "removed from the internet."
)

# ============================================================
# UI STYLES
# ============================================================
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

:root {
  --bg: #f6f7fb;
  --card: #ffffff;
  --border: #e3e8f0;
  --ink: #0f172a;
  --muted: #5b6b83;
  --primary: #4f46e5;
  --primary-dark: #4338ca;
  --primary-soft: #eef2ff;
  --green: #16a34a;
  --green-soft: #ecfdf5;
  --green-border: #bbf7d0;
  --red: #dc2626;
  --red-soft: #fef2f2;
  --red-border: #fecaca;
  --shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 8px 24px -12px rgba(15, 23, 42, 0.12);
}

html, body, [class*="css"] {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

[data-testid="stAppViewContainer"] {
  background: var(--bg);
}

[data-testid="stHeader"] {
  background: transparent;
}

.block-container {
  max-width: 1200px;
  padding-top: 2rem;
  padding-bottom: 3rem;
  padding-left: 1.5rem;
  padding-right: 1.5rem;
}

#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {
  visibility: hidden;
}

/* ---------- Theme toggle ---------- */
.st-key-dark_toggle {
  display: flex;
  justify-content: flex-end;
}
.st-key-dark_toggle [data-testid="stWidgetLabel"] p {
  color: var(--muted);
  font-size: 0.85rem;
  font-weight: 600;
}

/* ---------- Hero ---------- */
.hero {
  padding: 36px 28px;
  background: linear-gradient(180deg, #f2f5ff 0%, #f8faff 100%);
  border: 1px solid #e6ebf7;
  border-radius: 20px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 6px 20px -10px rgba(79, 70, 229, 0.1);
  margin-bottom: 32px;
}
.hero-inner {
  max-width: 900px;
  margin: 0 auto;
  text-align: center;
}
.hero-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 16px;
  border-radius: 999px;
  background: var(--card);
  border: 1px solid #dbe3f2;
  color: var(--primary);
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  box-shadow: var(--shadow);
  margin-bottom: 22px;
}
.badge-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #22c55e;
  flex-shrink: 0;
}
.hero .hero-title {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-size: clamp(2.125rem, 5vw, 3.25rem);
  font-weight: 800;
  line-height: 1.05;
  letter-spacing: -1px;
  color: #0b1220;
  margin: 0 0 10px;
  padding: 0;
}
.hero .hero-title .accent {
  background: linear-gradient(90deg, #4f46e5, #7c3aed);
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
  color: transparent;
}
.hero .hero-subtitle {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-size: clamp(1.125rem, 2.2vw, 1.375rem);
  font-weight: 600;
  color: var(--primary);
  letter-spacing: 0.02em;
  margin: 0 0 16px;
}
.hero .hero-desc {
  max-width: 700px;
  margin: 0 auto;
  color: var(--muted);
  font-size: 0.9375rem;
  line-height: 1.6;
}
@media (max-width: 640px) {
  .hero {
    padding: 28px 20px;
  }
}

/* ---------- Metric cards ---------- */
.metric-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}
@media (max-width: 1024px) {
  .metric-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
@media (max-width: 640px) {
  .metric-grid {
    grid-template-columns: 1fr;
  }
}
.metric-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 20px;
  box-shadow: var(--shadow);
  height: 100%;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.metric-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 28px -12px rgba(79, 70, 229, 0.28);
}
.metric-icon {
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background: var(--primary-soft);
  color: var(--primary);
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 14px;
}
.metric-label {
  font-size: 0.68rem;
  font-weight: 700;
  letter-spacing: 0.15em;
  color: var(--muted);
  margin-bottom: 5px;
}
.metric-value {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--ink);
  line-height: 1.35;
}

/* ---------- Section titles ---------- */
.section-title {
  margin: 32px 0 16px;
}

/* ---------- Analyze card ---------- */
.st-key-analyze_card {
  gap: 16px !important;
  background: var(--card) !important;
  border: 1px solid var(--border) !important;
  border-radius: 20px !important;
  box-shadow: var(--shadow) !important;
  padding: 28px 32px 32px !important;
  margin-top: 32px;
}
@media (max-width: 640px) {
  .st-key-analyze_card {
    padding: 20px 18px 24px !important;
  }
}
.analyze-heading h3 {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-size: 1.35rem;
  font-weight: 800;
  color: var(--ink);
  margin: 0;
  letter-spacing: -0.01em;
}
.analyze-heading p {
  color: var(--muted);
  font-size: 0.95rem;
  margin: 4px 0 0;
}
.section-title h2 {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-size: 1.55rem;
  font-weight: 800;
  color: var(--ink);
  margin: 0 0 0.35rem;
  letter-spacing: -0.01em;
}
.section-title p {
  color: var(--muted);
  font-size: 0.95rem;
  margin: 0;
}

/* ---------- Text area ---------- */
[data-testid="stTextArea"] textarea {
  background: var(--card);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 0.95rem 1.05rem;
  font-size: 0.98rem;
  line-height: 1.65;
  color: var(--ink);
  box-shadow: var(--shadow);
}
[data-testid="stTextArea"] textarea:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.14);
}
[data-testid="stTextArea"] textarea::placeholder {
  color: #94a3b8;
}

/* ---------- Analyze button ---------- */
.st-key-analyze_btn button {
  width: 100%;
  background: var(--primary);
  color: #ffffff;
  border: none;
  border-radius: 12px;
  padding: 0.85rem 1rem;
  font-size: 1.02rem;
  font-weight: 700;
  letter-spacing: 0.01em;
  box-shadow: 0 8px 20px -8px rgba(79, 70, 229, 0.5);
  transition: all 0.15s ease;
}
.st-key-analyze_btn button:hover {
  background: var(--primary-dark);
  box-shadow: 0 10px 26px -8px rgba(79, 70, 229, 0.6);
  transform: translateY(-1px);
}
.st-key-analyze_btn button:active {
  transform: translateY(0);
}

/* ---------- Example buttons ---------- */
p.example-label {
  font-size: 0.8rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: var(--muted);
  margin: 24px 0 12px;
}
.st-key-real_btn button,
.st-key-fake_btn button {
  width: 100%;
  background: var(--card);
  color: var(--primary);
  border: 1.5px solid #c9d4f5;
  border-radius: 12px;
  padding: 0.7rem 1rem;
  font-weight: 600;
  font-size: 0.95rem;
  transition: all 0.15s ease;
}
.st-key-real_btn button:hover,
.st-key-fake_btn button:hover {
  background: var(--primary-soft);
  border-color: var(--primary);
}

/* ---------- Result card ---------- */
.result-card {
  display: flex;
  align-items: flex-start;
  gap: 1.1rem;
  border-radius: 16px;
  padding: 1.6rem 1.7rem;
  border: 1px solid;
  margin-top: 24px;
}
.result-real {
  background: var(--green-soft);
  border-color: var(--green-border);
}
.result-fake {
  background: var(--red-soft);
  border-color: var(--red-border);
}
.result-icon {
  width: 54px;
  height: 54px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.result-real .result-icon {
  background: #d1fae5;
  color: var(--green);
}
.result-fake .result-icon {
  background: #fee2e2;
  color: var(--red);
}
.result-kicker {
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: var(--muted);
  margin-bottom: 0.3rem;
}
.result-title {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-size: clamp(1.6rem, 3.5vw, 2rem);
  font-weight: 800;
  letter-spacing: 0.02em;
  line-height: 1.1;
}
.result-real .result-title { color: #15803d; }
.result-fake .result-title { color: #b91c1c; }
.result-card .result-desc {
  color: var(--muted);
  font-size: 0.97rem;
  margin: 0.55rem 0 0;
  line-height: 1.6;
}

/* ---------- Confidence ---------- */
.confidence-block {
  margin-top: 1rem;
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 1.15rem 1.35rem;
  box-shadow: var(--shadow);
}
.conf-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.7rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: var(--ink);
}
.conf-value {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-weight: 800;
  font-size: 1.2rem;
}
.conf-bar {
  height: 10px;
  border-radius: 999px;
  background: #e2e8f0;
  overflow: hidden;
}
.conf-fill {
  height: 100%;
  border-radius: 999px;
  transition: width 0.6s ease;
}
.fill-real {
  background: linear-gradient(90deg, #34d399, #16a34a);
}
.fill-fake {
  background: linear-gradient(90deg, #f87171, #dc2626);
}
.conf-real .conf-value { color: #15803d; }
.conf-fake .conf-value { color: #b91c1c; }

/* ---------- Warning ---------- */
.warn-box {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  margin-top: 1.1rem;
  padding: 0.85rem 1.1rem;
  border-radius: 12px;
  background: #fffbeb;
  border: 1px solid #fde68a;
  color: #92400e;
  font-size: 0.92rem;
  font-weight: 500;
}

/* ---------- How it works ---------- */
.step-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 1.5rem 1.5rem 1.6rem;
  box-shadow: var(--shadow);
  height: 100%;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.step-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 28px -12px rgba(79, 70, 229, 0.28);
}
.step-num {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-size: 2rem;
  font-weight: 800;
  color: var(--primary);
  letter-spacing: 0.02em;
  margin-bottom: 0.7rem;
}
.step-card h3 {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-size: 0.92rem;
  font-weight: 800;
  letter-spacing: 0.09em;
  color: var(--ink);
  margin: 0 0 0.6rem;
}
.step-card p {
  color: var(--muted);
  font-size: 0.9rem;
  line-height: 1.65;
  margin: 0;
}

/* ---------- Technology ---------- */
.tech-wrap {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem;
  margin-top: 0.4rem;
}
.tech-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.5rem 1.05rem;
  border-radius: 999px;
  background: var(--primary-soft);
  border: 1px solid #dbe4f0;
  color: #3730a3;
  font-size: 0.86rem;
  font-weight: 600;
}
.tech-pill .pill-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--primary);
}

/* ---------- Disclaimer ---------- */
.disclaimer {
  display: flex;
  align-items: flex-start;
  gap: 0.8rem;
  margin-top: 40px;
  padding: 1.15rem 1.3rem;
  border-radius: 14px;
  background: #f1f5f9;
  border: 1px solid var(--border);
  color: #64748b;
}
.disclaimer .disc-icon {
  color: #94a3b8;
  flex-shrink: 0;
  margin-top: 2px;
}
.disclaimer strong {
  display: block;
  color: #475569;
  font-size: 0.9rem;
  margin-bottom: 0.3rem;
}
.disclaimer p {
  font-size: 0.86rem;
  line-height: 1.65;
  margin: 0;
}

/* ---------- Footer ---------- */
.footer-divider {
  border: none;
  border-top: 1px solid var(--border);
  margin: 40px 0 24px;
}
.footer {
  text-align: center;
  color: var(--muted);
}
.footer .footer-brand {
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
  font-weight: 700;
  font-size: 0.95rem;
  color: var(--ink);
  margin: 0 0 0.35rem;
}
.footer .footer-tech {
  font-size: 0.82rem;
  margin: 0;
}

/* ============================================================
   DARK MODE (CSS-driven - activated by the theme toggle)
   ============================================================ */
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) {
  color-scheme: dark;
  --bg: #0b1120;
  --card: #121b31;
  --border: #22304d;
  --ink: #e6edf7;
  --muted: #94a3b8;
  --primary: #818cf8;
  --primary-dark: #6366f1;
  --primary-soft: rgba(99, 102, 241, 0.14);
  --green: #34d399;
  --green-soft: rgba(16, 185, 129, 0.12);
  --green-border: rgba(52, 211, 153, 0.35);
  --red: #f87171;
  --red-soft: rgba(239, 68, 68, 0.12);
  --red-border: rgba(248, 113, 113, 0.35);
  --shadow: 0 1px 2px rgba(0, 0, 0, 0.35), 0 10px 30px -14px rgba(0, 0, 0, 0.55);
}

[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .hero {
  background: linear-gradient(180deg, #131d38 0%, #0d1526 100%);
  border-color: #22304d;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .hero-badge {
  border-color: #2c3c61;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .hero .hero-title {
  color: #f1f5f9;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) [data-testid="stTextArea"] textarea::placeholder {
  color: #5b6b83;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .st-key-real_btn button,
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .st-key-fake_btn button {
  border-color: #33456e;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .st-key-real_btn button:hover,
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .st-key-fake_btn button:hover {
  border-color: var(--primary);
  background: rgba(99, 102, 241, 0.16);
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .result-real .result-title {
  color: #34d399;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .result-fake .result-title {
  color: #f87171;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .result-real .result-icon {
  background: rgba(16, 185, 129, 0.18);
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .result-fake .result-icon {
  background: rgba(239, 68, 68, 0.18);
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .conf-real .conf-value {
  color: #34d399;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .conf-fake .conf-value {
  color: #f87171;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .conf-bar {
  background: #1c2942;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .warn-box {
  background: rgba(245, 158, 11, 0.12);
  border-color: rgba(245, 158, 11, 0.35);
  color: #fbbf24;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .tech-pill {
  color: #c7d2fe;
  border-color: #2c3c61;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .disclaimer {
  background: #0e1626;
  color: #8fa3bf;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .disclaimer strong {
  color: #cbd5e1;
}
[data-testid="stAppViewContainer"]:has(.st-key-dark_toggle input:checked) .disclaimer .disc-icon {
  color: #5b6b83;
}
"""

# ============================================================
# ICONS (inline SVG)
# ============================================================
ICON_SHIELD_CHECK = """<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1 1 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/></svg>"""
ICON_SHIELD_X = """<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1 1 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9.5 9.5 5 5"/><path d="m14.5 9.5-5 5"/></svg>"""
ICON_CHIP = """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M1 9h3M1 15h3M20 9h3M20 15h3"/></svg>"""
ICON_LAYERS = """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 2 8.5 4.5-8.5 4.5L3.5 6.5z"/><path d="m3.5 12 8.5 4.5 8.5-4.5"/><path d="m3.5 17.5 8.5 4.5 8.5-4.5"/></svg>"""
ICON_TARGET = """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>"""
ICON_SCALE = """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/></svg>"""
ICON_INFO = """<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>"""


def metric_card(label, value, icon):
    return f"""
    <div class="metric-card">
      <div class="metric-icon">{icon}</div>
      <div class="metric-label">{label}</div>
      <div class="metric-value">{value}</div>
    </div>
    """


# ============================================================
# APP RENDER
# ============================================================
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

# ---------- 0. Theme toggle (UI only) ----------
top_l, top_r = st.columns([7, 1], gap="medium")
with top_r:
    st.toggle("Dark Mode", value=True, key="dark_toggle")

# ---------- 1. Hero ----------
st.markdown(
    f"""
    <div class="hero">
      <div class="hero-inner">
        <div class="hero-badge"><span class="badge-dot"></span>AI-POWERED &bull; NLP &bull; MACHINE LEARNING</div>
        <h1 class="hero-title">NewsGuard <span class="accent">AI</span></h1>
        <p class="hero-subtitle">Fake News Detection System</p>
        <p class="hero-desc">Analyze news content using Natural Language Processing and Machine Learning to identify whether it resembles fake or real news.</p>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- 2. Model information cards ----------
st.markdown(
    f"""
    <div class="metric-grid">
      {metric_card("MODEL", "Logistic Regression", ICON_CHIP)}
      {metric_card("FEATURE EXTRACTION", "TF-IDF", ICON_LAYERS)}
      {metric_card("TEST ACCURACY", "99.25%", ICON_TARGET)}
      {metric_card("CLASSIFICATION", "Fake / Real", ICON_SCALE)}
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- 3. Main analysis area (primary workspace card) ----------
with st.container(border=True, key="analyze_card"):
    st.markdown(
        """
        <div class="analyze-heading">
          <h3>Analyze News</h3>
          <p>Paste a news article or detailed news-style content below.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.text_area(
        "News content",
        key="news_input",
        placeholder="Paste the headline and article content here...",
        height=220,
        label_visibility="collapsed",
    )
    analyze_clicked = st.button("Analyze News", key="analyze_btn", type="primary", width="stretch")

# ---------- 4. Example inputs ----------
st.markdown('<p class="example-label">Try an Example</p>', unsafe_allow_html=True)
e1, e2 = st.columns(2, gap="medium")


def load_real_example():
    st.session_state["news_input"] = REAL_EXAMPLE
    st.session_state.pop("prediction", None)


def load_fake_example():
    st.session_state["news_input"] = FAKE_EXAMPLE
    st.session_state.pop("prediction", None)


with e1:
    st.button("Real News Example", key="real_btn", on_click=load_real_example, width="stretch")
with e2:
    st.button("Fake News Example", key="fake_btn", on_click=load_fake_example, width="stretch")

# ---------- 5 & 6. Prediction + confidence (uses existing backend) ----------
if analyze_clicked:
    input_text = st.session_state.get("news_input", "").strip()
    if not input_text:
        st.markdown(
            '<div class="warn-box">⚠️ Please paste some news content before analyzing.</div>',
            unsafe_allow_html=True,
        )
    else:
        remove_number1=remove_number(input_text)
        remove_punch1=remove_punch(remove_number1)
        remove_stopwords1=remove_stopwords(remove_punch1)
        vector_fit=tdik.transform([remove_stopwords1])
        result=model.predict(vector_fit)
        proba = model.predict_proba(vector_fit)[0]
        confidence = float(max(proba)) * 100
        st.session_state["prediction"] = {"label": int(result[0]), "confidence": confidence}

if st.session_state.get("prediction") is not None:
    pred = st.session_state["prediction"]
    is_real = pred["label"] == 1
    confidence = pred["confidence"]

    if is_real:
        status, desc = "REAL NEWS", "The model classified this content as resembling real news."
        icon, result_class, conf_class = ICON_SHIELD_CHECK, "result-real", "conf-real"
    else:
        status, desc = "FAKE NEWS", "The model classified this content as resembling fake news."
        icon, result_class, conf_class = ICON_SHIELD_X, "result-fake", "conf-fake"

    st.markdown(
        f"""
        <div class="result-card {result_class}">
          <div class="result-icon">{icon}</div>
          <div>
            <div class="result-kicker">ANALYSIS RESULT</div>
            <div class="result-title">{status}</div>
            <p class="result-desc">{desc}</p>
          </div>
        </div>
        <div class="confidence-block {conf_class}">
          <div class="conf-head"><span>Model Confidence</span><span class="conf-value">{confidence:.2f}%</span></div>
          <div class="conf-bar"><div class="conf-fill fill-{'real' if is_real else 'fake'}" style="width:{confidence:.2f}%"></div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- 7. How it works ----------
st.markdown(
    """
    <div class="section-title">
      <h2>How It Works</h2>
      <p>The machine-learning pipeline behind every analysis.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

s1, s2, s3 = st.columns(3, gap="medium")
with s1:
    st.markdown(
        """
        <div class="step-card">
          <div class="step-num">01</div>
          <h3>TEXT PREPROCESSING</h3>
          <p>Lowercase conversion, number removal, punctuation removal and stopword removal.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with s2:
    st.markdown(
        """
        <div class="step-card">
          <div class="step-num">02</div>
          <h3>TF-IDF</h3>
          <p>Cleaned text is transformed into numerical TF-IDF features using unigram and bigram features.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with s3:
    st.markdown(
        """
        <div class="step-card">
          <div class="step-num">03</div>
          <h3>CLASSIFICATION</h3>
          <p>Logistic Regression analyzes the extracted features and predicts Fake or Real News.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- 8. Technology section ----------
st.markdown(
    """
    <div class="section-title">
      <h2>Technology Stack</h2>
      <p>Built with proven tools for NLP and machine learning.</p>
    </div>
    <div class="tech-wrap">
      <span class="tech-pill"><span class="pill-dot"></span>Python</span>
      <span class="tech-pill"><span class="pill-dot"></span>Pandas</span>
      <span class="tech-pill"><span class="pill-dot"></span>NLTK</span>
      <span class="tech-pill"><span class="pill-dot"></span>Scikit-learn</span>
      <span class="tech-pill"><span class="pill-dot"></span>TF-IDF</span>
      <span class="tech-pill"><span class="pill-dot"></span>Logistic Regression</span>
      <span class="tech-pill"><span class="pill-dot"></span>Streamlit</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- 9. Disclaimer ----------
st.markdown(
    f"""
    <div class="disclaimer">
      <div class="disc-icon">{ICON_INFO}</div>
      <div>
        <strong>Important Note</strong>
        <p>This application is a machine-learning based text classifier. It identifies linguistic patterns learned from the training dataset. It does not independently verify claims against external sources and should not be treated as a definitive fact-checking system.</p>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- 10. Footer ----------
st.markdown(
    """
    <hr class="footer-divider">
    <div class="footer">
      <p class="footer-brand">NewsGuard AI &bull; Fake News Detection System</p>
      <p class="footer-tech">Built with Python, Scikit-learn, NLTK &amp; Streamlit</p>
    </div>
    """,
    unsafe_allow_html=True,
)
