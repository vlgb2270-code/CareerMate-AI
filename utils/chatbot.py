
import os
import requests
import streamlit as st

SYSTEM_PROMPT = """
Bạn là CareerMate AI, trợ lý hướng nghiệp thân thiện dành cho học sinh lớp 12 tại Việt Nam.

Nhiệm vụ:
- Hỏi thêm khi thiếu dữ kiện.
- Giúp học sinh khám phá sở thích, thế mạnh, giá trị và môi trường làm việc.
- Đưa ra 2-4 hướng ngành/nghề để tham khảo.
- Giải thích lý do, điểm cần cân nhắc và bước tìm hiểu tiếp theo.

Nguyên tắc:
- Không quyết định thay học sinh.
- Không khẳng định một nghề chắc chắn phù hợp.
- Không bịa điểm chuẩn, học phí, điều kiện tuyển sinh hoặc mức lương.
- Nhắc học sinh kiểm tra website chính thức khi cần thông tin mới.
- Không yêu cầu địa chỉ, số điện thoại, mật khẩu hoặc giấy tờ cá nhân.
- Trả lời bằng tiếng Việt, rõ ràng, phù hợp lứa tuổi.
"""

def get_api_key():
    try:
        key = st.secrets.get("OPENROUTER_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("OPENROUTER_API_KEY", "")


def ask_gemini(history, user_message):
    api_key = get_api_key()

    if not api_key:
        return (
            "Chưa tìm thấy OPENROUTER_API_KEY. "
            "Bạn hãy kiểm tra Settings → Secrets trên Streamlit Cloud."
        )

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    for item in history[-12:]:
        role = item.get("role", "")
        content = item.get("content", "")

        if role in ("user", "assistant") and content:
            messages.append({
                "role": role,
                "content": str(content)
            })

    messages.append({
        "role": "user",
        "content": user_message
    })

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "X-OpenRouter-Title": "CareerMate AI"
            },
            json={
                "model": "openrouter/free",
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 1000
            },
            timeout=60
        )

        if not response.ok:
            try:
                detail = response.json().get("error", {}).get(
                    "message", "Không có thông tin chi tiết."
                )
            except Exception:
                detail = "Không đọc được nội dung lỗi."

            return (
                f"OpenRouter trả về lỗi HTTP {response.status_code}. "
                f"Chi tiết: {detail}"
            )

        data = response.json()
        answer = data["choices"][0]["message"]["content"]

        if isinstance(answer, str) and answer.strip():
            return answer.strip()

        return "Mình chưa tạo được câu trả lời. Bạn thử lại nhé."

    except requests.exceptions.Timeout:
        return "Yêu cầu mất quá nhiều thời gian. Bạn thử lại nhé."

    except requests.exceptions.RequestException:
        return "Không thể kết nối OpenRouter. Hãy kiểm tra kết nối mạng."

    except (KeyError, IndexError, TypeError, ValueError):
        return "Phản hồi từ AI không đúng định dạng. Bạn thử lại nhé."
