"""Atlassian Document Format: from a subset of Markdown when writing, to plain text when reading.

The subset: paragraphs, line breaks inside a paragraph, bullet and numbered lists, fenced code
blocks, **bold**, *italic*, `code`, [text](address) and bare addresses. Anything else passes as
text.
"""
import re

INLINE = re.compile(
    r"(?P<code>`[^`]+`)"
    r"|(?P<link>\[(?P<link_text>[^\]]+)\]\((?P<href>[^)\s]+)\))"
    r"|(?P<bold>\*\*(?P<bold_text>.+?)\*\*)"
    r"|(?P<italic>(?<![\w*])\*(?P<italic_text>[^*\s][^*]*?)\*(?![\w*]))"
    r"|(?P<url>https?://[^\s<>()\[\]]*[^\s<>()\[\].,;:!?'\"])"
)
BULLET = re.compile(r"^[-*] +(.*)$")
NUMBERED = re.compile(r"^\d+[.)] +(.*)$")
FENCE = re.compile(r"^```\s*(\S*)\s*$")


def from_markdown(text: str) -> dict:
    return {"version": 1, "type": "doc", "content": _blocks(text.replace("\r\n", "\n").split("\n"))}


def _blocks(lines: list) -> list:
    blocks, index = [], 0
    while index < len(lines):
        line = lines[index]
        fence = FENCE.match(line)
        if not line.strip():
            index += 1
        elif fence:
            end = next((i for i in range(index + 1, len(lines)) if lines[i].strip() == "```"), len(lines))
            code = {"type": "codeBlock", "content": [{"type": "text", "text": "\n".join(lines[index + 1:end])}]}
            if fence.group(1):
                code["attrs"] = {"language": fence.group(1)}
            blocks.append(code)
            index = end + 1
        elif BULLET.match(line) or NUMBERED.match(line):
            pattern = BULLET if BULLET.match(line) else NUMBERED
            items = []
            while index < len(lines) and pattern.match(lines[index]):
                items.append({"type": "listItem", "content": [_paragraph([pattern.match(lines[index]).group(1)])]})
                index += 1
            blocks.append({"type": "bulletList" if pattern is BULLET else "orderedList", "content": items})
        else:
            start = index
            while index < len(lines) and lines[index].strip() and not _starts_block(lines[index]):
                index += 1
            blocks.append(_paragraph(lines[start:index]))
    return blocks


def _starts_block(line: str) -> bool:
    return bool(FENCE.match(line) or BULLET.match(line) or NUMBERED.match(line))


def _paragraph(lines: list) -> dict:
    content = []
    for number, line in enumerate(lines):
        if number:
            content.append({"type": "hardBreak"})
        content.extend(_inline(line))
    return {"type": "paragraph", "content": content}


def _inline(text: str, marks: tuple = ()) -> list:
    nodes, position = [], 0
    for match in INLINE.finditer(text):
        nodes.extend(_text(text[position:match.start()], marks))
        if match.group("code"):
            nodes.extend(_text(match.group("code")[1:-1], marks + ({"type": "code"},)))
        elif match.group("link"):
            nodes.extend(_inline(match.group("link_text"), marks + (_link(match.group("href")),)))
        elif match.group("bold"):
            nodes.extend(_inline(match.group("bold_text"), marks + ({"type": "strong"},)))
        elif match.group("italic"):
            nodes.extend(_inline(match.group("italic_text"), marks + ({"type": "em"},)))
        else:
            nodes.extend(_text(match.group("url"), marks + (_link(match.group("url")),)))
        position = match.end()
    nodes.extend(_text(text[position:], marks))
    return nodes


def _link(href: str) -> dict:
    return {"type": "link", "attrs": {"href": href}}


def _text(text: str, marks: tuple) -> list:
    if not text:
        return []
    node = {"type": "text", "text": text}
    if marks:
        node["marks"] = list(marks)
    return [node]


def to_text(node) -> str:
    """The readable text of an ADF document, with its line breaks and its addresses."""
    if not node:
        return ""
    return _render(node).strip("\n")


def _render(node: dict) -> str:
    kind = node.get("type")
    attrs = node.get("attrs") or {}
    inner = "".join(_render(child) for child in node.get("content") or [])
    if kind == "text":
        return _render_text(node)
    if kind == "hardBreak":
        return "\n"
    if kind in ("paragraph", "heading", "blockquote", "panel", "rule", "codeBlock", "table", "mediaSingle"):
        return _render_block(kind, attrs, inner, node) + "\n\n"
    if kind in ("bulletList", "orderedList"):
        return _render_list(kind, node) + "\n\n"
    if kind in ("mention", "emoji", "status", "date"):
        return attrs.get("text") or attrs.get("shortName") or str(attrs.get("timestamp", ""))
    if kind in ("inlineCard", "blockCard", "embedCard"):
        return attrs.get("url", "")
    return inner


def _render_text(node: dict) -> str:
    text = node.get("text", "")
    for mark in node.get("marks") or []:
        href = (mark.get("attrs") or {}).get("href")
        if mark.get("type") == "link" and href and href != text:
            text = f"{text} ({href})"
    return text


def _render_block(kind: str, attrs: dict, inner: str, node: dict) -> str:
    if kind == "heading":
        return "#" * attrs.get("level", 1) + " " + inner.strip()
    if kind in ("blockquote", "panel"):
        return "\n".join("> " + line for line in inner.strip("\n").split("\n"))
    if kind == "rule":
        return "---"
    if kind == "codeBlock":
        return "```" + attrs.get("language", "") + "\n" + inner + "\n```"
    if kind == "table":
        return "\n".join("| " + " | ".join(_render(cell).strip().replace("\n", " ") for cell in row.get("content") or [])
                         + " |" for row in node.get("content") or [])
    if kind == "mediaSingle":
        return inner or "[attachment]"
    return inner.strip("\n")


def _render_list(kind: str, node: dict) -> str:
    lines = []
    for number, item in enumerate(node.get("content") or [], start=1):
        bullet = f"{number}. " if kind == "orderedList" else "- "
        body = _render(item).strip("\n").split("\n")
        lines.append(bullet + body[0])
        lines.extend("  " + line if line else line for line in body[1:])
    return "\n".join(lines)
