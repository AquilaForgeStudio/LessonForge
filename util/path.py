import sys
import os
from pathlib import Path

if getattr(sys, "frozen", False):
    INTERNAL_DIR = Path(sys._MEIPASS)
else :
    INTERNAL_DIR = Path(__file__).resolve().parents[1]
if getattr(sys, "frozen", False):
    APPDATA_DIR = Path(os.getenv("APPDATA")) / "LessonForge"
else :
    APPDATA_DIR = Path(__file__).resolve().parents[1]

def internal_path(path: str) :
    """
    파일 경로를 디렉터리로 반환합니다.
    param path: 파일 경로(/로 구분하여) 입력
    """
    return INTERNAL_DIR / path

def appdata_path(path: str) :
    """
    프로그램의 APPDATA 경로를 반환합니다
    param path: 파일 경로(/로 구분하여) 입력
    """
    return APPDATA_DIR / path