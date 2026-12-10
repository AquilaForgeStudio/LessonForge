from pathlib import Path


def load_file(file_path) :
    """
    전달받은 파일 경로를 확인합니다
    """

    path = Path(file_path)

    if not path.exists():
        print(f"[FILE LOADER] 파일을 찾을 수 없습니다: {path}")
        return None

    if not path.is_file():
        print(f"[FILE LOADER] 파일이 아닙니다: {path}")
        return None

    print(f"[FILE LOADER] 파일 경로: {path.resolve()}")
    print(f"[FILE LOADER] 파일 이름: {path.name}")
    print(f"[FILE LOADER] 확장자: {path.suffix.lower()}")

    return path.resolve()