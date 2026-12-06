import streamlit as st
from utils.ui import apply_theme, hero, section_title

st.set_page_config(page_title="CareerMate AI", page_icon="🧭", layout="wide")
apply_theme()

hero(
    "CAREERMATE AI",
    "Hiểu bản thân – Khám phá nghề nghiệp – Tự tin lựa chọn",
    "Trợ lý định hướng nghề nghiệp dành cho học sinh lớp 12. AI đồng hành để gợi ý và giải thích, không quyết định thay bạn."
)

st.write("")
section_title("Bắt đầu hành trình khám phá", "Chọn một khu vực để tiếp tục")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown('<div class="feature-card"><div class="feature-icon">🤓</div><h3>Khám phá bản thân</h3><p>Trả lời khảo sát ngắn về sở thích, thế mạnh và cách học tập.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/1_Kham_pha_ban_than.py", label="Làm khảo sát →")
with c2:
    st.markdown('<div class="feature-card"><div class="feature-icon">🤖</div><h3>Trò chuyện với AI</h3><p>Đặt câu hỏi, nhận gợi ý và yêu cầu AI giải thích lý do.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/2_Tu_van_AI.py", label="Mở tư vấn AI →")
with c3:
    st.markdown('<div class="feature-card"><div class="feature-icon">🧩</div><h3>Khám phá ngành học</h3><p>Tìm hiểu nhóm ngành, đặc điểm công việc và hướng học tập.</p></div>', unsafe_allow_html=True)
    st.page_link("pages/3_Kham_pha_nganh.py", label="Khám phá ngành →")

st.write("")
section_title("CareerMate AI hoạt động như thế nào?", "Một quy trình đơn giản, minh bạch")
steps = st.columns(4)
for col, num, title, desc in zip(
    steps,
    ["01", "02", "03", "04"],
    ["Tiếp nhận", "Phân tích", "Gợi ý", "Đánh giá"],
    ["Lắng nghe câu hỏi và thông tin bạn tự nguyện chia sẻ.",
     "Đối chiếu sở thích, thế mạnh và tiêu chí nghề nghiệp.",
     "Đề xuất hướng tham khảo kèm lý do và câu hỏi tiếp nối.",
     "Kiểm tra độ phù hợp, nhận diện giả định và xác minh thông tin."]
):
    with col:
        st.markdown(f'<div class="step-card"><span>{num}</span><h4>{title}</h4><p>{desc}</p></div>', unsafe_allow_html=True)

st.info("Lưu ý: Kết quả từ AI chỉ mang tính tham khảo. Hãy đối chiếu với thông tin tuyển sinh chính thức, trải nghiệm thực tế và trao đổi với gia đình, giáo viên hoặc chuyên viên hướng nghiệp.")

with st.sidebar:
    st.markdown("### 🧭 CareerMate AI")
    st.caption("Phiên bản học tập – lớp 12")
    st.markdown("---")
    st.markdown("**Điều hướng**")
    st.page_link("app.py", label="Trang chủ", icon="🏠")
    st.page_link("pages/1_Kham_pha_ban_than.py", label="Khám phá bản thân", icon="🤓")
    st.page_link("pages/2_Tu_van_AI.py", label="Tư vấn AI", icon="🤖")
    st.page_link("pages/3_Kham_pha_nganh.py", label="Khám phá ngành", icon="🧩")
    st.page_link("pages/4_Bao_cao.py", label="Báo cáo cá nhân", icon="📊")
