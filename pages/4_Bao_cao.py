import json
import streamlit as st
from utils.ui import apply_theme, hero, section_title
from utils.recommendation import recommend_groups

st.set_page_config(page_title="Báo cáo | CareerMate AI", page_icon="📊", layout="wide")
apply_theme()
hero("BÁO CÁO ĐỊNH HƯỚNG", "Tóm tắt để bạn tiếp tục tìm hiểu", "Báo cáo dựa trên khảo sát đã thực hiện trong phiên hiện tại, không phải kết luận hay đánh giá năng lực chính thức.")

survey = st.session_state.get("survey")
if not survey:
    st.info("Bạn chưa có dữ liệu khảo sát. Hãy hoàn thành trang Khám phá bản thân trước.")
    st.page_link("pages/1_Kham_pha_ban_than.py", label="Đi đến khảo sát →")
else:
    section_title("Hồ sơ khám phá")
    a, b = st.columns(2)
    with a:
        st.markdown("**Sở thích**")
        st.write(", ".join(survey["interests"]) or "Chưa chọn")
        st.markdown("**Thế mạnh tự đánh giá**")
        st.write(", ".join(survey["strengths"]) or "Chưa chọn")
    with b:
        st.markdown("**Môn học quan tâm**")
        st.write(", ".join(survey["subjects"]) or "Chưa chọn")
        st.markdown("**Phong cách môi trường**")
        st.write(", ".join(survey["work_style"]) or "Chưa chọn")
    results = recommend_groups(survey["interests"], survey["strengths"], survey["subjects"], survey["work_style"])
    section_title("Nhóm ngành nên tìm hiểu")
    for name, score, desc in results:
        st.markdown(f"**{name}** · {score} điểm trùng khớp sơ bộ")
        st.write(desc)
    section_title("Kế hoạch hành động đề xuất")
    for item in [
        "Chọn 2 nhóm ngành bạn tò mò nhất và đọc chương trình đào tạo của ít nhất 2 trường.",
        "Tìm hiểu môn học, hoạt động thực hành, cơ hội nghề nghiệp và yêu cầu đầu vào.",
        "Trao đổi với giáo viên hướng nghiệp, người đang học/người làm trong ngành.",
        "Đối chiếu thông tin tuyển sinh trên website chính thức trước khi đưa ra quyết định."
    ]:
        st.markdown(f"- {item}")
    export_data = {
        "survey": survey,
        "recommendations": [{"group": n, "match_count": s, "description": d} for n, s, d in results],
        "note": "Gợi ý tham khảo, không phải kết luận nghề nghiệp."
    }
    st.download_button("Tải báo cáo JSON", json.dumps(export_data, ensure_ascii=False, indent=2), file_name="careermate_report.json", mime="application/json")
