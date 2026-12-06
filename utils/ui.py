import streamlit as st

def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'Be Vietnam Pro', sans-serif; }
    .stApp { background: #f5f8ff; }
    [data-testid="stSidebar"] { background: linear-gradient(180deg,#102b55,#174b7d); }
    [data-testid="stSidebar"] * { color: #f4f8ff !important; }
    .hero { padding: 2.1rem 2.2rem; border-radius: 24px; color: white;
        background: linear-gradient(120deg,#12315e 0%,#176b91 55%,#4f8fc6 100%);
        box-shadow: 0 14px 35px rgba(25,70,120,.15); }
    .hero-kicker { letter-spacing: .18em; font-size: .78rem; font-weight: 800; opacity: .82; }
    .hero h1 { font-size: clamp(2rem,4vw,3.1rem); margin: .45rem 0; color: white; }
    .hero p { font-size: 1.02rem; max-width: 850px; opacity: .93; margin-bottom: 0; }
    .feature-card,.step-card { background:white; border:1px solid #e5edf8; border-radius:18px;
        padding:1.25rem; min-height:190px; box-shadow:0 8px 24px rgba(20,55,95,.05); }
    .feature-icon { font-size:2rem; }
    .feature-card h3 { color:#173d68; margin:.5rem 0; }
    .feature-card p,.step-card p { color:#64748b; font-size:.92rem; }
    .step-card { min-height:170px; }
    .step-card span { color:#1685a8; font-weight:800; letter-spacing:.1em; }
    .step-card h4 { color:#173d68; margin:.55rem 0; }
    .section-sub { color:#64748b; margin-top:-.5rem; margin-bottom:1rem; }
    div.stButton > button, div.stDownloadButton > button { border-radius:12px; font-weight:700; }
    [data-testid="stMetric"] { background:white; padding:1rem; border-radius:15px; border:1px solid #e5edf8; }
    </style>
    """, unsafe_allow_html=True)

def hero(title, subtitle, description):
    st.markdown(
        f'<div class="hero"><div class="hero-kicker">AI CAREER GUIDANCE</div>'
        f'<h1>{title}</h1><p><b>{subtitle}</b><br>{description}</p></div>',
        unsafe_allow_html=True
    )

def section_title(title, subtitle=None):
    st.subheader(title)
    if subtitle:
        st.markdown(f'<div class="section-sub">{subtitle}</div>', unsafe_allow_html=True)
