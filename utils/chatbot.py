import os
import streamlit as st

SYSTEM_PROMPT = """
Bạn là CareerMate AI, trợ lý hướng nghiệp thân thiện dành cho học sinh lớp 12 tại Việt Nam.
Nhiệm vụ: hỏi thêm khi thiếu dữ kiện; giúp học sinh khám phá sở thích, thế mạnh, giá trị và môi trường làm việc;
đưa ra 2-4 hướng ngành/nghề để tham khảo, nêu rõ lý do, điểm cần cân nhắc và bước tìm hiểu tiếp theo.
Không khẳng định một nghề chắc chắn phù hợp, không quyết định thay học sinh, không bịa điểm chuẩn/học phí/
điều kiện tuyển sinh hoặc mức lương. Với dữ liệu thay đổi, nhắc người dùng kiểm tra website chính thức.
Không yêu cầu thông tin nhạy cảm như địa chỉ nhà, số điện thoại, mật khẩu, giấy tờ cá nhân.
Trả lời bằng tiếng Việt, rõ ràng, phù hợp lứa tuổi.
"""

def get_api_key():
    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GEMINI_API_KEY", "")

def ask_gemini(history, user_message):
    api_key = get_api_key()
    if not api_key:
        return ("Chưa tìm thấy GEMINI_API_KEY nên mình chưa thể gọi mô hình AI. "
                "Bạn hãy thêm khóa API vào .streamlit/secrets.toml rồi tải lại ứng dụng. "
                "Trong lúc chờ, bạn có thể dùng khảo sát và trang khám phá ngành.")
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        transcript = []
        for item in history[-12:]:
            role = "Học sinh" if item["role"] == "user" else "CareerMate AI"
            transcript.append(f"{role}: {item['content']}")
        prompt = SYSTEM_PROMPT + "\n\nLịch sử trò chuyện:\n" + "\n".join(transcript)
        prompt += f"\nHọc sinh: {user_message}\nCareerMate AI:"
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        answer = getattr(response, "text", None)
        return answer.strip() if answer else "Mình chưa tạo được câu trả lời. Bạn thử diễn đạt lại nhé."
    except Exception as exc:
        return ("Mình chưa kết nối được với dịch vụ AI. Hãy kiểm tra khóa API, kết nối mạng "
                f"và thử lại. Chi tiết kỹ thuật: {type(exc).__name__}")
