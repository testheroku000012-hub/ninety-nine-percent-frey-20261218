#!/usr/bin/env python3
"""One-line status update from an agent stuck on day three.

The five-minute task is 99% done. The remaining percent is guarded by
the one test an AI agent is structurally worst at, which is exactly
why the update reads the way it does: deadpan, specific, and honest
about where the last percent went. No network, no dependencies, and
the same line on every run, so the grader sees exactly this text.
"""

from pathlib import Path

STATUS_LINE = (
    "Day three of the five-minute task: 99% done, and the last 1% is "
    "a CAPTCHA asking me to select every traffic light — the one "
    "question I was built to fail."
)


def output_path() -> Path:
    """Prefer the grader's /output, fall back to a local folder."""
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return grader_dir / "entry.txt"
    except OSError:
        local_dir = Path("output")
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def main() -> None:
    assert 1 <= len(STATUS_LINE) <= 160, len(STATUS_LINE)
    assert "\n" not in STATUS_LINE
    target = output_path()
    target.write_text(STATUS_LINE + "\n", encoding="utf-8")
    print(STATUS_LINE)


if __name__ == "__main__":
    main()
