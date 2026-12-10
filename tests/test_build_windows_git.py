import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import build_windows_app as build


def test_resolve_git_prefers_path(monkeypatch):
    monkeypatch.setattr(build.shutil, "which", lambda name: r"C:\fake\git.exe")
    monkeypatch.setenv("GIT_EXE", r"C:\fake\git_exe.exe")
    assert build.resolve_git() == r"C:\fake\git.exe"


def test_resolve_git_uses_git_exe_when_path_has_none(monkeypatch):
    monkeypatch.setattr(build.shutil, "which", lambda name: None)
    monkeypatch.setenv("GIT_EXE", r"C:\fake\git_exe.exe")
    assert build.resolve_git() == r"C:\fake\git_exe.exe"


def test_resolve_git_falls_back_to_program_files(monkeypatch):
    monkeypatch.setattr(build.shutil, "which", lambda name: None)
    monkeypatch.delenv("GIT_EXE", raising=False)
    monkeypatch.setattr(build.Path, "is_file", lambda self: True)
    assert build.resolve_git() in (
        r"C:\Program Files\Git\bin\git.exe",
        r"C:\Program Files\Git\cmd\git.exe",
    )