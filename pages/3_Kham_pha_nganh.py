import json
from pathlib import Path
import streamlit as st
from utils.ui import apply_theme, hero, section_title

st.set_page_config(page_title="Khám phá ngành | CareerMate AI", page_icon="🧩", layout="wide")
apply_theme()
hero("KHÁM PHÁ NGÀNH HỌC", "Tìm hiểu trước khi lựa chọn", "Danh mục dưới đây là gợi ý khởi đầu. Nội dung tuyển sinh cụ thể cần được xác minh tại trường và cơ sở đào tạo.")

data_path = Path(__file__).resolve().parents[1] / "data" / "majors.json"
with open(data_path, "r", encoding="utf-8") as f:
    majors = json.load(f)

query = st.text_input("Tìm theo tên ngành hoặc từ khóa", placeholder="Ví dụ: dữ liệu, thiết kế, sức khỏe...")
categories = ["Tất cả"] + sorted({m["group"] for m in majors})
category = st.selectbox("Lọc theo nhóm ngành", categories)

filtered = []
for major in majors:
    match_text = query.lower() in (major["name"] + " " + major["group"] + " " + major["description"]).lower()
    match_group = category == "Tất cả" or major["group"] == category
    if match_text and match_group:
        filtered.append(major)

section_title(f"Các ngành gợi ý ({len(filtered)})")
if not filtered:
    st.info("Chưa tìm thấy ngành phù hợp với từ khóa này.")
for major in filtered:
    with st.expander(f'{major["name"]} · {major["group"]}'):
        st.write(major["description"])
        st.markdown("**Có thể phù hợp nếu bạn quan tâm:** " + ", ".join(major["interests"]))
        st.markdown("**Nên tìm hiểu thêm:** " + major["research"])
