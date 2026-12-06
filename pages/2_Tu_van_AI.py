import streamlit as st
from utils.ui import apply_theme, hero, section_title
from utils.chatbot import ask_gemini

st.set_page_config(page_title="Tư vấn AI | CareerMate AI", page_icon="🤖", layout="wide")
apply_theme()
hero("TRÒ CHUYỆN VỚI CAREERMATE AI", "Hỏi – khám phá – kiểm chứng", "Bạn có thể hỏi về sở thích, ngành học, kỹ năng cần chuẩn bị hoặc cách so sánh các lựa chọn.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.sidebar:
    st.markdown("### 💬 Gợi ý câu hỏi")
    prompts = [
        "Mình thích Toán và Tin học, nên tìm hiểu nhóm ngành nào?",
        "Làm sao biết một ngành học có phù hợp với mình?",
        "Hãy hỏi mình từng câu để hiểu sở thích nghề nghiệp.",
        "Mình nên tìm hiểu gì trước khi chọn trường đại học?"
    ]
    for p in prompts:
        if st.button(p, use_container_width=True):
            st.session_state["pending_prompt"] = p

section_title("Cuộc trò chuyện")
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

pending = st.session_state.pop("pending_prompt", None)
user_input = st.chat_input("Nhập câu hỏi của bạn...")
if pending:
    user_input = pending

if user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    with st.chat_message("assistant"):
        with st.spinner("CareerMate AI đang suy nghĩ..."):
            answer = ask_gemini(st.session_state.chat_history[:-1], user_input)
        st.markdown(answer)
    st.session_state.chat_history.append({"role": "assistant", "content": answer})

if st.session_state.chat_history:
    if st.button("Xóa cuộc trò chuyện"):
        st.session_state.chat_history = []
        st.rerun()

st.warning("AI có thể hiểu sai hoặc đưa thông tin chưa cập nhật. Hãy yêu cầu AI nêu lý do, điểm chưa chắc chắn và nguồn cần kiểm tra. Không chia sẻ địa chỉ, số điện thoại, mật khẩu hoặc dữ liệu riêng tư.")
