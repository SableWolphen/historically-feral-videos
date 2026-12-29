"""Portable locations shared by renderers. No publishing side effects."""
import os
import tempfile
from pathlib import Path

ROOT = Path(os.getenv("HF_ROOT", Path(__file__).resolve().parents[2])).expanduser().resolve()
WORK = Path(os.getenv("HF_WORK_ROOT", Path(tempfile.gettempdir()) / "historically-feral")).expanduser().resolve()
MODEL_DIR = Path(os.getenv("HF_MODEL_DIR", Path.home() / "tts")).expanduser().resolve()

def directory(env, default):
    path = Path(os.getenv(env, str(default))).expanduser().resolve()
    path.mkdir(parents=True, exist_ok=True)
    return str(path) + os.sep

def root_string():
    return str(ROOT) + os.sep
