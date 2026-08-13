#!/usr/bin/env python3
"""Emit a compact repository inventory without reading file contents."""

from __future__ import annotations

import argparse
import os
from collections import Counter
from pathlib import Path


DEFAULT_EXCLUDES = {
    ".git", ".hg", ".svn", ".cache", ".next", ".nuxt", ".pytest_cache",
    ".mypy_cache", ".ruff_cache", ".tox", ".venv", "venv", "node_modules",
    "vendor", "dist", "build", "out", "target", "coverage", "__pycache__",
}

KEY_FILES = {
    "agents.md", "contributing.md", "project_map.md", "project_state.md", "version",
    "package.json", "pnpm-workspace.yaml", "yarn.lock", "package-lock.json", "pnpm-lock.yaml",
    "pyproject.toml", "requirements.txt", "cargo.toml", "go.mod", "pom.xml",
    "build.gradle", "settings.gradle", "composer.json", "gemfile", "dockerfile",
    "docker-compose.yml", "compose.yml", "makefile", "justfile", "tsconfig.json",
}

ENTRY_STEMS = {"main", "index", "app", "server", "client", "router", "routes", "bootstrap"}


def relative(path: Path, root: Path) -> str:
    value = path.relative_to(root).as_posix()
    return value or "."


def scan(root: Path, max_depth: int, excludes: set[str]) -> dict[str, object]:
    extensions: Counter[str] = Counter()
    directories: Counter[str] = Counter()
    skipped: Counter[str] = Counter()
    key_files: list[str] = []
    entries: list[str] = []
    total = 0

    for current, dirnames, filenames in os.walk(root, followlinks=False):
        current_path = Path(current)
        kept: list[str] = []
        for dirname in sorted(dirnames):
            if dirname in excludes:
                skipped[dirname] += 1
            else:
                kept.append(dirname)
        dirnames[:] = kept

        for filename in sorted(filenames):
            path = current_path / filename
            if path.is_symlink():
                continue
            total += 1
            rel = Path(relative(path, root))
            suffix = path.suffix.lower() or "[no extension]"
            extensions[suffix] += 1

            parts = rel.parts[:-1]
            for depth in range(1, min(len(parts), max_depth) + 1):
                directories["/".join(parts[:depth])] += 1
            if not parts:
                directories["[root]"] += 1

            lower_name = filename.lower()
            if lower_name in KEY_FILES or lower_name.startswith("readme"):
                key_files.append(rel.as_posix())
            if path.stem.lower() in ENTRY_STEMS and len(rel.parts) <= max_depth + 2:
                entries.append(rel.as_posix())

    return {
        "total": total,
        "extensions": extensions,
        "directories": directories,
        "skipped": skipped,
        "key_files": sorted(key_files),
        "entries": sorted(entries),
    }


def render(root: Path, data: dict[str, object], limit: int, max_depth: int) -> str:
    extensions = data["extensions"]
    directories = data["directories"]
    skipped = data["skipped"]
    assert isinstance(extensions, Counter)
    assert isinstance(directories, Counter)
    assert isinstance(skipped, Counter)

    lines = [
        "# Repository Inventory",
        "",
        "> Generated from paths only; use it for routing, then verify claims in source code.",
        "",
        f"- Root: `{root.name}`",
        f"- Files scanned: {data['total']}",
        f"- Directory summary depth: {max_depth}",
        f"- Excluded directory names: {', '.join(sorted(skipped)) or 'none encountered'}",
        "",
        "## Largest directory groups",
        "",
        "| Path | Descendant files |",
        "|------|------------------|",
    ]
    for name, count in directories.most_common(limit):
        lines.append(f"| `{name}` | {count} |")

    lines.extend(["", "## File types", "", "| Extension | Files |", "|-----------|-------|"])
    for name, count in extensions.most_common(limit):
        lines.append(f"| `{name}` | {count} |")

    lines.extend(["", "## High-signal files", ""])
    high_signal = list(data["key_files"])
    lines.extend(f"- `{item}`" for item in high_signal[:limit])
    if len(high_signal) > limit:
        lines.append(f"- … {len(high_signal) - limit} more; search by exact filename when needed")
    if not high_signal:
        lines.append("- None detected.")

    lines.extend(["", "## Possible entry points", ""])
    entries = list(data["entries"])
    lines.extend(f"- `{item}`" for item in entries[:limit])
    if len(entries) > limit:
        lines.append(f"- … {len(entries) - limit} more; narrow by target module")
    if not entries:
        lines.append("- None detected by filename heuristic.")
    lines.extend(["", "> This inventory is not a project map. Do not infer ownership or data flow from filenames alone.", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    parser.add_argument("--max-depth", type=int, default=3, choices=range(1, 7))
    parser.add_argument("--limit", type=int, default=40, choices=range(5, 101))
    parser.add_argument("--exclude", action="append", default=[], help="additional directory name")
    parser.add_argument("--output", help="optional Markdown output path; stdout by default")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    text = render(root, scan(root, args.max_depth, DEFAULT_EXCLUDES | set(args.exclude)), args.limit, args.max_depth)
    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
