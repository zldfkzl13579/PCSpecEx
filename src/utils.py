def get_size(bytes, suffix=""):
    if bytes is None or bytes == 0:
        return "N/A"
    
    factor = 1024
    # B를 포함하여 단위 목록 정의 (suffix=""이므로 중복 제거)
    for unit in ["B", "KB", "MB", "GB", "TB", "PB"]: 
        if bytes < factor:
            # f-string에서 suffix를 사용하지 않음
            return f"{bytes:.2f} {unit}" 
        bytes /= factor
    return f"{bytes:.2f} PB"