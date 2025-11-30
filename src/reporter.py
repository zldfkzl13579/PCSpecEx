# src/reporter.py (Full Version)
import os
from datetime import datetime
import json

def generate_report_text(data):
    """딕셔너리 데이터를 텍스트 포맷 문자열로 변환합니다."""
    lines = []
    lines.append("==========================================")
    lines.append(f"   PCSpecEx - System Specification Report")
    lines.append("==========================================")
    lines.append(f"Generated At: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")

    # 1. OS
    if 'os' in data:
        lines.append("[ Operating System ]")
        lines.append(f"OS: {data['os'].get('name', 'N/A')}")
        lines.append(f"Version: {data['os'].get('version', 'N/A')}")
        lines.append("")

    # 2. CPU
    if 'cpu' in data:
        lines.append("[ CPU (Processor) ]")
        lines.append(f"Model: {data['cpu'].get('model', 'N/A')}")
        lines.append(f"Cores: {data['cpu'].get('physical_cores', 'N/A')} Physical / {data['cpu'].get('total_threads', 'N/A')} Logical")
        lines.append("")

    # 3. RAM
    if 'ram' in data:
        lines.append("[ RAM (Memory) ]")
        lines.append(f"Total: {data['ram'].get('total', 'N/A')}")
        lines.append(f"Available: {data['ram'].get('available', 'N/A')}")
        lines.append(f"Usage: {data['ram'].get('percent', 'N/A')}")
        lines.append("")

    # 4. GPU
    if 'gpu' in data:
        lines.append("[ GPU (Graphics) ]")
        for i, gpu in enumerate(data['gpu'], 1):
            lines.append(f"#{i} Model: {gpu.get('name', 'Unknown')}")
            lines.append(f"   VRAM: {gpu.get('vram', 'N/A')}")
        lines.append("")

    # 5. Disk
    if 'disk' in data:
        lines.append("[ Disk (Storage) ]")
        for disk in data['disk']:
            lines.append(f"Drive {disk.get('mountpoint', 'N/A')}")
            # 물리 디스크 정보가 있으면 표시
            if 'physical_disk' in disk:
                 lines.append(f" - Physical: {disk['physical_disk']}")
            lines.append(f" - Total: {disk.get('total', 'N/A')}")
            lines.append(f" - Used:  {disk.get('used', 'N/A')} ({disk.get('percent', 'N/A')})")
            lines.append(f" - Free:  {disk.get('free', 'N/A')}")
        lines.append("")

    # 6. Network
    if 'network' in data:
        lines.append("[ Network ]")
        lines.append(f"Hostname: {data['network'].get('hostname', 'N/A')}")
        lines.append(f"IP Address: {data['network'].get('ip', 'N/A')}")
        lines.append(f"MAC Address: {data['network'].get('mac', 'N/A')}")
        lines.append("")
    
    lines.append("==========================================")
    lines.append("Created by PCSpecEx")
    
    return "\n".join(lines)

def save_to_file(data, output_dir="."):
    """텍스트 파일로 저장하고 파일명을 반환합니다."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"PCSpec_{timestamp}.txt"
    filepath = os.path.join(output_dir, filename)

    content = generate_report_text(data)
    
    # 디버깅용 출력
    print(f"[DEBUG] Saving report to: {filepath}")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    
    return filepath