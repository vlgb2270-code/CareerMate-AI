
import os
import streamlit as st

SYSTEM_PROMPT = """
Bạn là CareerMate AI, trợ lý hướng nghiệp thân thiện dành cho học sinh lớp 12 tại Việt Nam.

Nhiệm vụ:
- Hỏi thêm khi thiếu dữ kiện.
- Giúp học sinh khám phá sở thích, thế mạnh, giá trị và môi trường làm việc.
- Đưa ra 2-4 hướng ngành/nghề để tham khảo.
- Giải thích lý do, điểm cần cân nhắc và bước tìm hiểu tiếp theo.

Nguyên tắc:
- Không khẳng định một nghề chắc chắn phù hợp.
- Không quyết định thay học sinh.
- Không bịa điểm chuẩn, học phí, điều kiện tuyển sinh hoặc mức lương.
- Với dữ liệu thay đổi, nhắc học sinh kiểm tra website chính thức.
- Không yêu cầu địa chỉ nhà, số điện thoại, mật khẩu hoặc giấy tờ cá nhân.
- Trả lời bằng tiếng Việt, rõ ràng, phù hợp lứa tuổi.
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
        return (
            "Chưa tìm thấy GEMINI_API_KEY. "
            "Bạn hãy thêm khóa API vào Streamlit Cloud → Settings → Secrets."
        )

    try:
        from google import genai

        client = genai.Client(api_key=api_key)

        transcript = []

        for item in history[-12:]:
            role = (
                "Học sinh"
                if item.get("role") == "user"
                else "CareerMate AI"
            )
            content = item.get("content", "")
            transcript.append(f"{role}: {content}")

        prompt = (
            SYSTEM_PROMPT
            + "\n\nLịch sử trò chuyện:\n"
            + "\n".join(transcript)
            + f"\nHọc sinh: {user_message}\nCareerMate AI:"
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        answer = getattr(response, "text", None)

        if answer and answer.strip():
            return answer.strip()

        return "Mình chưa tạo được câu trả lời. Bạn thử diễn đạt lại nhé."

    except Exception as exc:
    from google.genai import errors

    if isinstance(exc, errors.APIError):
        return (
            f"Lỗi Gemini API: HTTP {exc.code}\n"
            f"Chi tiết: {exc.message}"
        )

    return f"Lỗi kết nối: {type(exc).__name__}"
