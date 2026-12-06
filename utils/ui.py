
import streamlit as st

def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Be Vietnam Pro', sans-serif;
    }

    /* Nền tổng thể */
    html,
    body,
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"] {
        background-color: #DCEBFA !important;
    }

    /* Giữ nội dung chính trong suốt để nhìn thấy nền */
    [data-testid="stMainBlockContainer"] {
        background: transparent !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #102B55, #174B7D);
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    /* Banner đầu trang */
    .hero {
        padding: 2.1rem 2.2rem;
        border-radius: 24px;
        color: #FFFFFF;
        background: linear-gradient(120deg, #12315E 0%, #176B91 55%, #4F8FC6 100%);
        box-shadow: 0 14px 35px rgba(25,70,120,.15);
    }

    .hero-kicker {
        letter-spacing: .18em;
        font-size: .78rem;
        font-weight: 800;
        opacity: .9;
    }

    .hero h1 {
        font-size: clamp(2rem,4vw,3.1rem);
        margin: .45rem 0;
        color: #FFFFFF;
    }

    .hero p {
        font-size: 1.02rem;
        max-width: 850px;
        color: #FFFFFF;
        opacity: .95;
        margin-bottom: 0;
    }

    /* Thẻ nội dung */
    .feature-card, .step-card {
        background: linear-gradient(145deg, #173B65, #24527A);
        border: 1px solid #477BA8;
        border-radius: 18px;
        padding: 1.25rem;
        min-height: 190px;
        box-shadow: 0 8px 24px rgba(20,55,95,.12);
        color: #FFFFFF;
    }

    .feature-icon {
        font-size: 2rem;
    }

    .feature-card h3 {
        color: #FFFFFF;
        margin: .5rem 0;
    }

    .feature-card p, .step-card p {
        color: #E3EEFF;
        font-size: .92rem;
    }

    /* Thẻ quy trình */
    .step-card {
        min-height: 170px;
    }

    .step-card span {
        color: #7DD3FC;
        font-weight: 800;
        letter-spacing: .1em;
    }

    .step-card h4 {
        color: #FFFFFF;
        margin: .55rem 0;
    }

    /* Tiêu đề phụ */
    .section-sub {
        color: #365878;
        margin-top: -.5rem;
        margin-bottom: 1rem;
    }

    /* Nút bấm */
    div.stButton > button,
    div.stDownloadButton > button {
        border-radius: 12px;
        font-weight: 700;
        background: #2878C8;
        color: #FFFFFF;
        border: 1px solid #2878C8;
    }

    div.stButton > button:hover,
    div.stDownloadButton > button:hover {
        background: #174B7D;
        color: #FFFFFF;
        border-color: #174B7D;
    }

    /* Các ô số liệu */
    [data-testid="stMetric"] {
        background: #173B65;
        padding: 1rem;
        border-radius: 15px;
        border: 1px solid #477BA8;
        color: #FFFFFF;
    }

    [data-testid="stMetric"] label,
    [data-testid="stMetric"] [data-testid="stMetricValue"],
    [data-testid="stMetric"] [data-testid="stMetricDelta"] {
        color: #FFFFFF !important;
    }

    /* Thông báo */
    [data-testid="stAlert"] {
        border-radius: 12px;
    }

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
        st.markdown(
            f'<div class="section-sub">{subtitle}</div>',
            unsafe_allow_html=True
        )
