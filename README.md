# 🖥️ PCSpecEx (PC Specification Extractor)

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)]()
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

**PCSpecEx**는 사용자의 컴퓨터 사양(OS, CPU, RAM, GPU, Disk, Network)을 자동으로 분석하여 가독성 높은 리포트 파일로 추출해 주는 도구입니다.

복잡한 명령어 없이, **더블 클릭 한 번**으로 내 컴퓨터의 상세 스펙을 영구 저장하세요.

---

## ✨ 주요 기능 (Features)

* **⚡ 원클릭 분석:** 실행 즉시 시스템 하드웨어 및 소프트웨어 정보를 수집합니다.
* **📊 상세 스펙 리포트:**
    * **OS:** 운영체제 이름, 버전, 빌드 번호, 아키텍처
    * **CPU:** 프로세서 모델명, 물리 코어 및 논리 스레드 수
    * **RAM:** 전체 메모리 용량, 사용 가능 용량, 메모리 점유율
    * **GPU:** 그래픽 카드 모델명 및 VRAM 용량 (Windows 환경 최적화)
    * **Disk:** 드라이브별 파티션 구성, 전체/사용 중/남은 용량
    * **Network:** 호스트명, 내부 IP 주소, MAC 주소
* **💾 자동 저장:** `PCSpec_YYYYMMDD_HHMMSS.txt` 형식으로 타임스탬프와 함께 저장되어 이력을 관리하기 쉽습니다.
* **🚀 포터블 (Portable):** 별도의 설치 과정 없이 단일 EXE 파일로 실행 가능합니다.

---

## 📦 설치 및 실행 (Installation & Usage)

### 1. 일반 사용자 (For Users)
1.  [Releases](https://github.com/your-username/PCSpecEx/releases) 페이지에서 최신 `PCSpecEx.exe`를 다운로드합니다.
2.  다운로드한 파일을 **더블 클릭**하여 실행합니다.
3.  분석이 완료되면 "완료" 팝업이 뜨며, 실행 파일과 같은 위치에 텍스트 리포트가 생성됩니다.

### 2. 개발자 (For Developers)

Python 3.8 이상의 환경이 필요합니다.

```bash
# 1. 저장소 클론 (Clone Repository)
git clone [https://github.com/your-username/PCSpecEx.git](https://github.com/your-username/PCSpecEx.git)
cd PCSpecEx

# 2. 의존성 설치 (Install Dependencies)
pip install -r requirements.txt

# 3. 소스 코드 실행 (Run Source)
python src/main.py
```

---

## 🛠️ 실행 파일 빌드 (Build EXE)

소스를 수정하고 직접 실행 파일(`exe`)을 만들고 싶다면 `PyInstaller`를 사용하세요.

```bash
# 빌드 명령어 실행
pyinstaller PCSpecEx.spec
```

빌드가 완료되면 `dist/` 폴더 안에 `PCSpecEx.exe` 파일이 생성됩니다.

---

## 📂 프로젝트 구조 (Project Structure)

```text
PCSpecEx/
├── src/
│   ├── main.py       # 프로그램 진입점 (Entry Point)
│   ├── extractor.py  # 하드웨어 정보 추출 로직 (Core Logic)
│   ├── reporter.py   # 리포트 포맷팅 및 파일 저장
│   └── utils.py      # 단위 변환 등 유틸리티 함수
├── requirements.txt  # 필요한 라이브러리 목록
├── PCSpecEx.spec     # PyInstaller 빌드 설정 파일
└── README.md         # 프로젝트 설명서
```

---

## 📝 라이선스 (License)

이 프로젝트는 [MIT License](LICENSE)를 따릅니다.