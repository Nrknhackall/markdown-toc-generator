"""Generate a Markdown table of contents from ATX and Setext headings."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path


def _strip_inline(text: str) -> str:
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"!?\[([^\]]*)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"`+([^`]+)`+", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[*_~]", "", text)
    return text.strip()


def slugify(heading: str) -> str:
    text = _strip_inline(heading).lower()
    result = []
    for char in text:
        category = unicodedata.category(char)
        if char.isspace():
            result.append("-")
        elif category[0] in {"L", "N", "M"} or char in "-_":
            result.append(char)
    slug = re.sub(r"-+", "-", "".join(result)).strip("-")
    return slug


def extract_headings(markdown: str) -> list[tuple[int, str]]:
    headings = []
    lines = markdown.splitlines()
    fence_char = None
    fence_length = 0
    index = 0
    while index < len(lines):
        line = lines[index]
        fence = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if fence:
            marker = fence.group(1)
            if fence_char is None:
                fence_char, fence_length = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_length:
                fence_char = None
            index += 1
            continue
        if fence_char:
            index += 1
            continue
        atx = re.match(r"^\s{0,3}(#{1,6})(?:\s+|$)(.*?)\s*#*\s*$", line)
        if atx:
            title = atx.group(2).strip()
            if title:
                headings.append((len(atx.group(1)), title))
            index += 1
            continue
        if index + 1 < len(lines) and line.strip() and re.fullmatch(r"\s{0,3}(=+|-+)\s*", lines[index + 1]):
            headings.append((1 if "=" in lines[index + 1] else 2, line.strip()))
            index += 2
            continue
        index += 1
    return headings


def generate_toc(markdown: str) -> str:
    headings = extract_headings(markdown)
    used: dict[str, int] = {}
    entries = []
    for level, title in headings:
        base = slugify(title)
        count = used.get(base, 0)
        used[base] = count + 1
        slug = f"{base}-{count}" if count else base
        entries.append(f"{'  ' * (level - 1)}- [{title}](#{slug})")
    return "\n".join(entries)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Generate a Markdown table of contents from a local Markdown file.")
    parser.add_argument("file", help="Markdown file path, or - to read standard input")
    args = parser.parse_args(argv)
    try:
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 2
    print(generate_toc(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
