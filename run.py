from pathlib import Path
import sys
import subprocess

if __name__ == "__main__":
    # Đảm bảo Streamlit tìm thấy app.py dù Thonny đang mở thư mục làm việc khác.
    project_dir = Path(__file__).resolve().parent
    command = [sys.executable, "-m", "streamlit", "run", str(project_dir / "app.py")]
    subprocess.run(command, cwd=project_dir, check=False)
