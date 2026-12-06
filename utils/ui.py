import streamlit as st


def apply_theme():
    st.markdown(
        """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Be Vietnam Pro', sans-serif;
    }

    /* 1. NỀN TỔNG THỂ & THANH HEADER */
    html,
    body,
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background-color: #DCEBFA !important;
        color: #102B55 !important;
    }

    [data-testid="stHeader"] {
        background-color: rgba(220, 235, 250, 0.9) !important;
    }

    [data-testid="stHeader"] * {
        color: #102B55 !important;
    }

    [data-testid="stMainBlockContainer"] {
        background: transparent !important;
    }

    /* 2. ÉP MÀU CHỮ XANH ĐẬM CHO VĂN BẢN & TIÊU ĐỀ TRÊN NỀN SÁNG */
    [data-testid="stMain"] h1,
    [data-testid="stMain"] h2,
    [data-testid="stMain"] h3,
    [data-testid="stMain"] h4,
    [data-testid="stMain"] p,
    [data-testid="stMain"] li,
    [data-testid="stMain"] label,
    [data-testid="stCaptionContainer"],
    [data-testid="stMarkdownContainer"] {
        color: #102B55 !important;
    }

    .section-sub {
        color: #365878 !important;
        margin-top: -.5rem;
        margin-bottom: 1rem;
        font-weight: 500;
    }

    /* 3. SIDEBAR (NỀN TỐI - CHỮ TRẮNG) */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #102B55, #174B7D) !important;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #FFFFFF !important;
    }

    /* Ô nhập liệu bên trong Sidebar vẫn giữ nền trắng - chữ tối để dễ nhìn */
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] textarea,
    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #102B55 !important;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] span {
        color: #102B55 !important;
    }

    /* 4. BANNER ĐẦU TRANG (HERO) */
    [data-testid="stMain"] .hero {
        padding: 2.1rem 2.2rem;
        border-radius: 24px;
        background: linear-gradient(120deg, #12315E 0%, #176B91 55%, #4F8FC6 100%) !important;
        box-shadow: 0 14px 35px rgba(25,70,120,.15);
    }

    [data-testid="stMain"] .hero,
    [data-testid="stMain"] .hero h1,
    [data-testid="stMain"] .hero p,
    [data-testid="stMain"] .hero b,
    [data-testid="stMain"] .hero div {
        color: #FFFFFF !important;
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
    }

    .hero p {
        font-size: 1.02rem;
        max-width: 850px;
        opacity: .95;
        margin-bottom: 0;
    }

    /* 5. THẺ NỘI DUNG & QUY TRÌNH (NỀN TỐI - CHỮ TRẮNG) */
    [data-testid="stMain"] .feature-card,
    [data-testid="stMain"] .step-card {
        background: linear-gradient(145deg, #173B65, #24527A) !important;
        border: 1px solid #477BA8;
        border-radius: 18px;
        padding: 1.25rem;
        min-height: 190px;
        box-shadow: 0 8px 24px rgba(20,55,95,.12);
    }

    .feature-icon {
        font-size: 2rem;
    }

    [data-testid="stMain"] .feature-card h3,
    [data-testid="stMain"] .step-card h4 {
        color: #FFFFFF !important;
        margin: .5rem 0;
    }

    [data-testid="stMain"] .feature-card p,
    [data-testid="stMain"] .step-card p {
        color: #E3EEFF !important;
        font-size: .92rem;
    }

    [data-testid="stMain"] .step-card {
        min-height: 170px;
    }

    [data-testid="stMain"] .step-card span {
        color: #7DD3FC !important;
        font-weight: 800;
        letter-spacing: .1em;
    }

    /* 6. CÁC KHỐI GIAO DIỆN STREAMLIT (EXPANDER, CHAT, FORM, INPUT) */
    [data-testid="stExpander"],
    [data-testid="stForm"],
    [data-testid="stChatMessage"] {
        background-color: rgba(255, 255, 255, 0.9) !important;
        border: 1px solid #B5D2EE !important;
        border-radius: 16px !important;
    }

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary *,
    [data-testid="stChatMessage"] * {
        color: #102B55 !important;
    }

    /* Ô nhập text, ô chat, selectbox & menu xổ xuống */
    [data-testid="stMain"] input,
    [data-testid="stMain"] textarea,
    [data-testid="stChatInput"] textarea,
    [data-testid="stMain"] [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #102B55 !important;
        border: 1px solid #96C0E6 !important;
    }

    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"],
    [role="option"] {
        background-color: #FFFFFF !important;
        color: #102B55 !important;
    }

    /* 7. NÚT BẤM (ÉP CHỮ TRẮNG KỂ CẢ THẺ <p> BÊN TRONG) */
    div.stButton > button,
    div.stDownloadButton > button,
    [data-testid="stFormSubmitButton"] > button {
        border-radius: 12px;
        font-weight: 700;
        background: #2878C8 !important;
        color: #FFFFFF !important;
        border: 1px solid #2878C8 !important;
    }

    div.stButton > button *,
    div.stDownloadButton > button *,
    [data-testid="stFormSubmitButton"] > button * {
        color: #FFFFFF !important;
    }

    div.stButton > button:hover,
    div.stDownloadButton > button:hover,
    [data-testid="stFormSubmitButton"] > button:hover {
        background: #174B7D !important;
        border-color: #174B7D !important;
    }

    /* 8. CÁC Ô SỐ LIỆU (METRIC) */
    [data-testid="stMetric"] {
        background: #173B65 !important;
        padding: 1rem;
        border-radius: 15px;
        border: 1px solid #477BA8;
    }

    [data-testid="stMetric"] * {
        color: #FFFFFF !important;
    }

    /* 9. THÔNG BÁO (ALERT) */
    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    [data-testid="stAlert"] * {
        color: #102B55 !important;
    }
    </style>
    """,
        unsafe_allow_html=True,
    )


def hero(title, subtitle, description):
    st.markdown(
        f'<div class="hero"><div class="hero-kicker">AI CAREER GUIDANCE</div>'
        f"<h1>{title}</h1><p><b>{subtitle}</b><br>{description}</p></div>",
        unsafe_allow_html=True,
    )


def section_title(title, subtitle=None):
    st.subheader(title)
    if subtitle:
        st.markdown(
            f'<div class="section-sub">{subtitle}</div>',
            unsafe_allow_html=True,
        )
