# CareerMate AI

Ứng dụng hướng nghiệp mẫu cho học sinh lớp 12, xây dựng bằng Streamlit theo kiến trúc kết hợp:
- `app.py` và `pages/`: giao diện, mỗi chức năng một trang.
- `utils/`: logic giao diện, chatbot Gemini và gợi ý nhóm ngành.
- `data/`: dữ liệu ngành mẫu dạng JSON.

## 1. Cài đặt trong Thonny
1. Mở Thonny, chọn **Tools → Manage packages...**
2. Tìm và cài `streamlit`.
3. Tìm và cài `google-genai`.
4. Nếu máy chưa có Python hỗ trợ pip, kiểm tra lại phần quản lý gói của Thonny.

## 2. Thêm khóa Gemini API
1. Tạo API key trong Google AI Studio.
2. Trong thư mục `.streamlit`, sao chép `secrets.toml.example` thành `secrets.toml`.
3. Mở `secrets.toml`, thay phần giá trị mẫu bằng API key thật.
4. Không gửi API key cho người khác và không đưa `secrets.toml` lên GitHub.

Ví dụ nội dung:
```toml
GEMINI_API_KEY = "API_KEY_CUA_BAN"
```

Nếu chưa thêm API key, giao diện vẫn mở được nhưng tính năng tư vấn AI sẽ báo chưa cấu hình.

## 3. Chạy bằng Thonny
1. Giải nén thư mục dự án.
2. Mở `run.py` bằng Thonny.
3. Chọn **Run → Run current script** (hoặc nhấn F5).
4. Khi Streamlit khởi động, mở địa chỉ `http://localhost:8501` trong trình duyệt.

Nếu trình duyệt không tự mở, hãy tự nhập địa chỉ trên. Muốn dừng ứng dụng, quay lại cửa sổ Shell/terminal đang chạy và nhấn Ctrl+C.

## 4. Lưu ý
- Khảo sát và hội thoại được lưu trong `st.session_state` của phiên đang chạy; tải lại hoặc kết thúc phiên có thể làm mất dữ liệu.
- Gợi ý ngành là minh họa dựa trên lựa chọn, không phải bài trắc nghiệm chuẩn hóa.
- Thông tin tuyển sinh, học phí, điểm chuẩn và nghề nghiệp cần kiểm tra ở nguồn chính thức.
- Không thu thập địa chỉ, số điện thoại, mật khẩu hay thông tin nhận dạng cá nhân của học sinh.
