"""Show course progress: runs each chapter's tests and updates progress/STATUS.md.

Usage:  uv run progress            (all chapters)
        uv run progress ch01       (one chapter, with test details)
"""
from __future__ import annotations

import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

def _find_root() -> Path:
    """The repo root: the nearest folder (from where you run) that has pyproject.toml."""
    for d in [Path.cwd(), *Path.cwd().parents]:
        if (d / "pyproject.toml").exists() and (d / "chapters").is_dir():
            return d
    return Path(__file__).resolve().parents[2]


ROOT = _find_root()
CHAPTERS = ROOT / "chapters"
STATUS = ROOT / "progress" / "STATUS.md"

# The 12 stages of the course book. Folder names are created as you reach them.
STAGES = [
    ("ch00_setup", "Setup"),
    ("ch01_tensors", "Tensors"),
    ("ch02_autograd", "Autograd"),
    ("ch03_training_loop", "Training loop"),
    ("ch04_cnns", "CNNs"),
    ("ch05_text", "Text"),
    ("ch06_attention", "Attention"),
    ("ch07_mini_gpt", "Mini-GPT"),
    ("ch08_hugging_face", "Hugging Face"),
    ("ch09_lora", "LoRA"),
    ("ch10_rag_app", "RAG + app"),
    ("ch11_profilelm", "ProfileLM"),
]


def run_tests(folder: Path, verbose: bool) -> tuple[int, int]:
    """Return (passed, total) for one chapter's tests."""
    cmd = [sys.executable, "-m", "pytest", str(folder), "-rN", "--no-header", "-p", "no:cacheprovider"]
    res = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    out = res.stdout + res.stderr
    if verbose:
        print(out)
    passed = sum(int(n) for n in re.findall(r"(\d+) passed", out))
    failed = sum(int(n) for n in re.findall(r"(\d+) (?:failed|error)", out))
    skipped = sum(int(n) for n in re.findall(r"(\d+) skipped", out))
    return passed, passed + failed + skipped


def bar(done: int, total: int, width: int = 12) -> str:
    if total == 0:
        return "." * width
    fill = round(width * done / total)
    return "#" * fill + "." * (width - fill)


def main() -> None:
    only = sys.argv[1] if len(sys.argv) > 1 else None
    rows = []
    setup_ok = (ROOT / ".venv").exists()
    for key, name in STAGES:
        if only and not key.startswith(only):
            continue
        folder = CHAPTERS / key
        if key == "ch00_setup":
            state, score = ("done" if setup_ok else "todo"), "-"
        elif not (folder / "test_exercises.py").exists():
            state, score = "locked", "-"
        else:
            p, t = run_tests(folder, verbose=bool(only))
            state = "done" if t and p == t else ("started" if p else "todo")
            score = f"{p}/{t}"
        rows.append((key, name, state, score))

    print(f"\n{'Stage':<22}{'Status':<10}{'Tests':<8}")
    for key, name, state, score in rows:
        p, t = (score.split("/") + ["0"])[:2] if "/" in score else ("0", "0")
        print(f"{name:<22}{state:<10}{score:<8}{bar(int(p), int(t)) if '/' in score else ''}")

    if only:
        return
    today = dt.date.today().isoformat()
    lines = [
        "# Status (auto-generated)",
        "",
        f"Last updated by `uv run progress` on {today}. Do not edit by hand; see PROGRESS.md for notes.",
        "",
        "| Stage | Status | Tests |",
        "|---|---|---|",
    ]
    lines += [f"| {name} | {state} | {score} |" for _, name, state, score in rows]
    STATUS.write_text("\n".join(lines) + "\n")
    print(f"\nWrote {STATUS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
