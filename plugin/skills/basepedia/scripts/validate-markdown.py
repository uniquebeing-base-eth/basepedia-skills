#!/usr/bin/env python3
"""Validate relative Markdown links and HTTPS source links."""

import re
import sys
from pathlib import Path
from urllib.parse import urlsplit


SKILL_ROOT = Path(__file__).resolve().parents[1]
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def is_https_url(value: str) -> bool:
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def main() -> int:
    errors = []
    for path in sorted(SKILL_ROOT.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for match in LINK_PATTERN.finditer(text):
            target = match.group(1).strip().split()[0].strip("<>")
            if target.startswith(("http://", "mailto:", "#")):
                if target.startswith("http://"):
                    errors.append(f"{path.relative_to(SKILL_ROOT)}: insecure HTTP link {target}")
                continue
            if target.startswith("https://"):
                if not is_https_url(target):
                    errors.append(f"{path.relative_to(SKILL_ROOT)}: invalid HTTPS link {target}")
                continue
            link_path = target.split("#", 1)[0]
            if not link_path:
                continue
            resolved = (path.parent / link_path).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(SKILL_ROOT)}: broken relative link {target}")

    if errors:
        print("Markdown validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("Relative Markdown links valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
