import streamlit as st
from utils.ui import apply_theme, hero, section_title
from utils.recommendation import recommend_groups

st.set_page_config(page_title="Khám phá bản thân | CareerMate AI", page_icon="🪞", layout="wide")
apply_theme()
hero("KHÁM PHÁ BẢN THÂN", "Bắt đầu từ điều bạn quan tâm và làm tốt", "Khảo sát này không phải bài kiểm tra tính cách. Hãy chọn những điều mô tả bạn ở thời điểm hiện tại.")

section_title("1. Sở thích và mối quan tâm")
interest_options = {
    "technology": "Công nghệ, máy tính",
    "business": "Kinh doanh, tổ chức",
    "biology": "Sinh học, sức khỏe",
    "helping": "Giúp đỡ và hỗ trợ người khác",
    "creative": "Sáng tạo, thiết kế",
    "art": "Nghệ thuật, hình ảnh",
    "social": "Các vấn đề xã hội"
}
strength_options = {
    "logic": "Tư duy logic, giải quyết vấn đề",
    "communication": "Giao tiếp, trình bày",
    "leadership": "Tổ chức, dẫn dắt nhóm",
    "careful": "Cẩn thận, chú ý chi tiết",
    "language": "Ngôn ngữ",
    "practical": "Thực hành, làm việc với thiết bị"
}
subject_options = {
    "math": "Toán",
    "physics": "Vật lý",
    "chemistry": "Hóa học",
    "biology": "Sinh học",
    "language": "Ngoại ngữ / Ngữ văn"
}
style_options = {
    "independent": "Làm việc độc lập",
    "social": "Làm việc cùng mọi người",
    "creative": "Có không gian sáng tạo",
    "practical": "Thực hành, tạo ra sản phẩm cụ thể"
}

with st.form("career_survey"):
    interests = st.multiselect("Bạn thường thích tìm hiểu hoặc làm gì?", list(interest_options), format_func=lambda x: interest_options[x])
    strengths = st.multiselect("Bạn thấy mình có thế mạnh nào?", list(strength_options), format_func=lambda x: strength_options[x])
    subjects = st.multiselect("Môn học bạn quan tâm hoặc muốn tìm hiểu sâu hơn", list(subject_options), format_func=lambda x: subject_options[x])
    work_style = st.multiselect("Môi trường học tập/làm việc bạn thiên về", list(style_options), format_func=lambda x: style_options[x])
    motivation = st.text_area("Điều bạn mong muốn ở công việc tương lai (không bắt buộc)", placeholder="Ví dụ: được sáng tạo, có ích cho cộng đồng, giải quyết vấn đề...")
    submitted = st.form_submit_button("Phân tích câu trả lời", type="primary")

if submitted:
    st.session_state["survey"] = {
        "interests": interests, "strengths": strengths, "subjects": subjects,
        "work_style": work_style, "motivation": motivation
    }
    st.success("Đã lưu câu trả lời trong phiên làm việc hiện tại.")
    results = recommend_groups(interests, strengths, subjects, work_style)
    section_title("2. Một số nhóm ngành nên tìm hiểu")
    if not any(x[1] for x in results):
        st.info("Bạn hãy chọn thêm một vài mục để hệ thống có cơ sở gợi ý.")
    for name, score, desc in results:
        st.markdown(f"**{name}** · Mức độ trùng khớp sơ bộ: {score}")
        st.write(desc)
        st.progress(min(score / 4, 1.0))
    st.caption("Điểm chỉ phản ánh số thẻ lựa chọn trùng với nhóm ngành, không phải xác suất thành công hay kết luận nghề nghiệp.")
else:
    st.info("Câu trả lời chỉ được dùng để tạo gợi ý trong ứng dụng ở phiên hiện tại. Không nhập thông tin nhận dạng cá nhân.")
