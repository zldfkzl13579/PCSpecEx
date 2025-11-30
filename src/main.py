# src/main.py
import sys
import ctypes  # Windows 팝업용
import os
from extractor import get_computer_info
from reporter import save_to_file

def show_popup(title, message):
    """Windows 네이티브 메시지 박스를 띄웁니다."""
    try:
        # 0x40은 정보 아이콘(Information Icon)
        ctypes.windll.user32.MessageBoxW(0, message, title, 0x40)
    except:
        # 팝업이 실패하면 콘솔에 출력
        print(f"[{title}] {message}")

def main():
    try:
        print("Analyzing System Info... Please wait.")
        
        # 1. 실행 경로 결정 (저장 위치 로직)
        if getattr(sys, 'frozen', False):
            # [EXE 실행 시]
            # sys.executable은 실행 중인 .exe 파일의 절대 경로입니다.
            # 따라서 application_path는 .exe 파일이 위치한 폴더가 됩니다.
            application_path = os.path.dirname(sys.executable)
        else:
            # [소스 코드(Python) 실행 시]
            # 개발 중에는 src 폴더의 상위(프로젝트 루트)에 저장합니다.
            current_dir = os.path.dirname(os.path.abspath(__file__))
            application_path = os.path.dirname(current_dir)

        # 2. 정보 추출
        spec_data = get_computer_info()
        
        # 3. 파일 저장 (위에서 결정한 application_path에 저장)
        saved_path = save_to_file(spec_data, output_dir=application_path)
        
        # 4. 완료 팝업
        msg = f"시스템 사양 분석이 완료되었습니다.\n\n파일 저장 위치:\n{saved_path}"
        show_popup("PCSpecEx 완료", msg)

    except Exception as e:
        error_msg = f"오류가 발생했습니다:\n{str(e)}"
        show_popup("PCSpecEx 오류", error_msg)

if __name__ == "__main__":
    main()