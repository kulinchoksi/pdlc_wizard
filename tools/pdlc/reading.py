"""Small offline Markdown subset. Source text never supplies HTML, URLs or attributes."""
from difflib import SequenceMatcher
from html import escape
import re

HEADING = re.compile(r"^(#{1,6})\s+(.+)$")
TOKEN = re.compile(r"`([^`]+)`|\*\*([^*]+)\*\*|\[([^\]]+)\]\(#[^)]+\)")


def inline(text):
    def style(match):
        code, bold, label = match.groups()
        if code:
            return f"<code>{code}</code>"
        return f"<strong>{bold}</strong>" if bold else label
    return TOKEN.sub(style, escape(text))


def cells(line):
    return [x.strip() for x in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def document(text, prefix):
    """Return HTML and line-to-section index. Prefix is an internal constant."""
    lines = text.splitlines()
    body, toc, sections = [], [], {}
    anchor, title = prefix, "Start"
    i = 0
    while i < len(lines):
        line = lines[i]
        start = i
        i += 1
        heading = HEADING.match(line)
        if i == 1 and line == "---" and "---" in lines[1:]:
            i = lines.index("---", 1) + 1
            body.append("<details><summary>Document metadata</summary><pre>" +
                        escape("\n".join(lines[1:i-1])) + "</pre></details>")
        elif line.startswith(("```", "~~~")):
            while i < len(lines) and not lines[i].startswith(line[:3]):
                i += 1
            body.append("<pre>" + escape("\n".join(lines[start+1:i])) + "</pre>")
            i = min(i + 1, len(lines))
        elif heading:
            marks, title = heading.groups()
            level = min(len(marks)+2, 6)
            anchor = f"{prefix}-{i}"
            body.append(f'<h{level} id="{anchor}">{inline(title)}</h{level}>')
            if level <= 5:
                toc.append(f'<a href="#{anchor}">{inline(title)}</a>')
        elif ("|" in line and i < len(lines) and "|" in lines[i]
              and all(re.fullmatch(r":?-+:?", x) for x in cells(lines[i]))):
            body.append('<div class="table"><table>')
            i += 1
            rows = [line]
            while i < len(lines) and "|" in lines[i]:
                rows.append(lines[i])
                i += 1
            for n, row in enumerate(rows):
                tag = "td" if n else "th"
                body.append("<tr>" + "".join(f"<{tag}>{inline(x)}</{tag}>" for x in cells(row)) + "</tr>")
            body.append("</table></div>")
        elif line.strip() in ("---", "***"):
            body.append("<hr>")
        elif line.strip():
            item = re.match(r"^\s*[-*+]\s+(.+)", line)
            body.append('<p class="item">• ' + inline(item[1]) + "</p>" if item
                        else "<p>" + inline(line) + "</p>")
        for n in range(start, i):
            sections[n] = (anchor, title)
    if toc:
        body.insert(0, '<details class="toc"><summary>Jump to section</summary>' +
                    "".join(toc) + "</details>")
    return "".join(body), sections


def changes(before, after, sections):
    old, new = before.splitlines(), after.splitlines()
    blocks = []
    for op, a, b, c, d in SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        anchor, title = sections[min(c, len(new)-1)]
        label = {"insert": "Added", "delete": "Removed", "replace": "Updated"}[op]
        large = max(b-a, d-c) > 8
        blocks.append(f'<article><b>{label}</b> · <a href="#{anchor}">View in latest · {inline(title)}</a>')
        if large:
            blocks.append(f"<details><summary>Compare {b-a} previous and {d-c} latest lines</summary>")
        if a < b:
            blocks.append('<pre class="minus">− Previous\n' + escape("\n".join(old[a:b])) + "</pre>")
        if c < d:
            blocks.append('<pre class="plus">+ Latest\n' + escape("\n".join(new[c:d])) + "</pre>")
        if large:
            blocks.append("</details>")
        blocks.append("</article>")
    return blocks.count("</article>"), "".join(blocks)
