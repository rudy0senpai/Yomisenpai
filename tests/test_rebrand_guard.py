from __future__ import annotations

from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ALLOWLIST_PATH = REPO / "tests" / "rebrand_allowlist.txt"
SCAN_ROOTS = (
    REPO / "src" / "mangacrisp_app",
    REPO / "packaging",
    REPO / "scripts",
    REPO / ".github" / "workflows",
)
SCAN_SUFFIXES = {".py", ".ps1", ".sh", ".yml", ".yaml", ".desktop", ".md", ".txt"}


def _allowlist() -> set[str]:
    lines = ALLOWLIST_PATH.read_text(encoding="utf-8").splitlines()
    return {
        line.strip()
        for line in lines
        if line.strip() and not line.strip().startswith("#")
    }


def _iter_scan_paths():
    for root in SCAN_ROOTS:
        if not root.is_dir():
            continue
        for path in root.rglob("*"):
            if path.is_file() and path.suffix in SCAN_SUFFIXES:
                yield path


def _violations(paths) -> list[str]:
    allowlist = _allowlist()
    violations: list[str] = []
    for path in paths:
        try:
            display = path.relative_to(REPO)
        except ValueError:
            display = path
        for number, line in enumerate(
            path.read_text(encoding="utf-8", errors="replace").splitlines(),
            start=1,
        ):
            if "MangaCrisp" in line and line.strip() not in allowlist:
                violations.append(f"{display}:{number}: {line.strip()}")
    return violations


def test_guard_allows_repo_tree() -> None:
    assert _violations(_iter_scan_paths()) == []


def test_guard_rejects_unlisted_name(tmp_path: Path) -> None:
    bad = tmp_path / "bad.py"
    bad.write_text('raise RuntimeError("MangaCrisp")\n', encoding="utf-8")
    assert _violations([bad])