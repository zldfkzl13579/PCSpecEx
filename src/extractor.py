import psutil
import platform
import socket
import uuid
import re
import subprocess  # nvidia-smi 호출용
from utils import get_size

def get_nvidia_vram_via_cli():
    """
    Windows WMI가 4GB 이상 VRAM을 못 읽을 때, 
    nvidia-smi 명령어를 통해 직접 정보를 가져옵니다.
    """
    try:
        # nvidia-smi로 메모리 총량(MiB)만 숫자만 딱 가져오는 명령어
        output = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"], 
            encoding='utf-8',
            creationflags=subprocess.CREATE_NO_WINDOW # 콘솔창 깜빡임 방지 (Windows 전용)
        )
        # 출력값 예시: "6144" (MiB 단위)
        mib_val = int(output.strip().split()[0])
        # get_size 함수는 Byte 단위를 받으므로 변환 (1 MiB = 1024 * 1024 Bytes)
        return get_size(mib_val * 1024 * 1024)
    except Exception:
        return None

def get_physical_disk_map():
    """
    논리 드라이브(C:)와 물리 디스크 모델(Samsung SSD...)을 매핑하는 딕셔너리를 반환합니다.
    { 'C:': 'Samsung SSD 970 EVO Plus 1TB', ... }
    """
    drive_map = {}
    try:
        import wmi
        w = wmi.WMI()
        
        # 1. 모든 물리 디스크 ID와 Caption(모델명) 가져오기
        disk_drive_map = {disk.DeviceID: disk.Caption for disk in w.Win32_DiskDrive()}
        
        # 2. 파티션 ID와 해당 파티션이 속한 물리 디스크 ID 연결
        partition_to_disk = {
            dptdp.Dependent.DeviceID: dptdp.Antecedent.DeviceID
            for dptdp in w.Win32_DiskDriveToDiskPartition()
        }
        
        # 3. 논리 디스크(C:, D:)와 파티션 ID 연결
        for ldtop in w.Win32_LogicalDiskToPartition():
            logical_disk = ldtop.Dependent.DeviceID # C:
            partition_id = ldtop.Antecedent.DeviceID # Disk #0, Partition #1
            
            # 파티션이 속한 물리 디스크 ID
            physical_disk_id = partition_to_disk.get(partition_id)
            
            # 최종 매핑
            if physical_disk_id and physical_disk_id in disk_drive_map:
                drive_map[logical_disk] = disk_drive_map[physical_disk_id]
            
    except Exception as e:
        # print(f"[ERROR] Disk mapping failed: {e}")
        pass
    return drive_map

def get_computer_info():
    """모든 시스템 정보를 수집하여 딕셔너리로 반환합니다."""
    info = {}

    # 1. OS Info (WMI를 사용하여 상세 에디션 정보 가져오기)
    uname = platform.uname()
    os_name = f"{uname.system} {uname.release}" # 기본값
    
    try:
        import wmi
        w = wmi.WMI()
        # Win32_OperatingSystem의 Caption에 "Microsoft Windows 11 Pro" 같은 상세 이름이 들어있음
        os_info = w.Win32_OperatingSystem()[0]
        os_name = os_info.Caption.strip()
    except:
        pass

    info['os'] = {
        'system': uname.system,
        'release': uname.release,
        'version': uname.version,
        'machine': uname.machine,
        'name': f"{os_name} ({uname.machine})"
    }

    # 2. CPU Info
    cpu_model = uname.processor
    try:
        import wmi
        w = wmi.WMI()
        # CPU 이름 깔끔하게 가져오기
        cpu_model = w.Win32_Processor()[0].Name
    except:
        pass

    info['cpu'] = {
        'model': cpu_model,
        'physical_cores': psutil.cpu_count(logical=False),
        'total_threads': psutil.cpu_count(logical=True),
    }

    # 3. RAM Info
    svmem = psutil.virtual_memory()
    info['ram'] = {
        'total': get_size(svmem.total),
        'available': get_size(svmem.available),
        'percent': f"{svmem.percent}%"
    }

    # 4. GPU Info (Hybrid Approach)
    gpus = []
    try:
        import wmi
        w = wmi.WMI()
        for video in w.Win32_VideoController():
            gpu_data = {
                'name': video.Name,
                'vram': "N/A"
            }
            
            # (A) 1차 시도: WMI를 통해 VRAM 확인
            vram_found = False
            if hasattr(video, 'AdapterRAM') and video.AdapterRAM is not None:
                raw_vram = int(video.AdapterRAM)
                if raw_vram > 0:
                    gpu_data['vram'] = get_size(raw_vram)
                    vram_found = True
            
            # (B) 2차 시도: WMI 실패(N/A)하고 + 이름에 NVIDIA가 있으면 -> nvidia-smi 호출
            if not vram_found and "NVIDIA" in video.Name.upper():
                fallback_vram = get_nvidia_vram_via_cli()
                if fallback_vram:
                    gpu_data['vram'] = fallback_vram

            gpus.append(gpu_data)

    except Exception as e:
        gpus.append({'name': f"GPU Info Error", 'vram': "N/A"})
    
    info['gpu'] = gpus

    # 5. Disk Info (물리 디스크 매핑 정보 추가)
    physical_map = get_physical_disk_map() # 미리 매핑 정보 생성
    disks = []
    
    for partition in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            # mountpoint는 "C:\" 형태이므로 "C:"로 변환하여 맵에서 검색
            # (WMI는 "C:" 형태로 저장하기 때문)
            drive_letter = partition.mountpoint.replace("\\", "")
            
            # 매핑된 물리 디스크 모델명 가져오기
            physical_model = physical_map.get(drive_letter, "Unknown Physical Disk")

            disks.append({
                'mountpoint': partition.mountpoint,
                'physical_disk': physical_model, # 물리 디스크 모델명 추가
                'total': get_size(usage.total),
                'used': get_size(usage.used),
                'free': get_size(usage.free),
                'percent': f"{usage.percent}%"
            })
        except PermissionError:
            continue
    info['disk'] = disks

    # 6. Network Info
    ip_address = "127.0.0.1"
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip_address = s.getsockname()[0]
        s.close()
    except:
        pass

    info['network'] = {
        'hostname': socket.gethostname(),
        'ip': ip_address,
        'mac': ':'.join(re.findall('..', '%012x' % uuid.getnode()))
    }

    return info