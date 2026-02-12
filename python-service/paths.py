# paths.py
from pathlib import Path
import os

BASE_OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "Outputs"))

IMAGE_DIR = BASE_OUTPUT_DIR / "images"
VIDEO_DIR = BASE_OUTPUT_DIR / "videos"
AUDIO_DIR = BASE_OUTPUT_DIR / "audio"

IMAGE_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
