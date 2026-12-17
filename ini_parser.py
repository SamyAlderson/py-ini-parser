"""Parser and renderer for a pragmatic subset of INI."""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Tuple, Union


class INIParseError(ValueError):
    """Raised when a line cannot be parsed."""


Section = Dict[str, str]
Document = Dict[str, Section]


def parse(text: str) -> Document:
    document: Document = {}
    current = document.setdefault("DEFAULT", {})
    for number, raw_line in enumerate(text.splitlines(), start=1):
        line = _strip_comment(raw_line).strip()
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            name = line[1:-1].strip()
            if not name:
                raise INIParseError(f"empty section name on line {number}")
            current = document.setdefault(name, {})
            continue
        if "=" not in line:
            raise INIParseError(f"missing '=' on line {number}: {raw_line!r}")
        key, _, value = line.partition("=")
        key = key.strip()
        if not key:
            raise INIParseError(f"empty key on line {number}")
        current[key] = _unquote(value.strip())
    return document


def parse_file(path: Union[str, Path]) -> Document:
    return parse(Path(path).read_text(encoding="utf-8"))


def render(document: Document) -> str:
    lines: List[str] = []
    default = document.get("DEFAULT", {})
    if default:
        lines.extend(_render_section(default))
    for name in sorted(document):
        if name == "DEFAULT":
            continue
        if lines:
            lines.append("")
        lines.append(f"[{name}]")
        lines.extend(_render_section(document[name]))
    return "\n".join(lines) + ("\n" if lines else "")


def _render_section(section: Section) -> List[str]:
    return [f"{key} = {_quote(value)}" for key, value in section.items()]


def _strip_comment(line: str) -> str:
    quoted = False
    for index, character in enumerate(line):
        if character == '"':
            quoted = not quoted
        elif character in "#;" and not quoted:
            return line[:index]
    return line


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] == '"':
        return value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return value


def _quote(value: str) -> str:
    if any(character in value for character in ' #;"'):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return value
