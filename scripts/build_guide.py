#!/usr/bin/env python3
"""Single-source Markdown -> HTML -> PDF builder with automated pre-flight checks."""

from __future__ import annotations

import html
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD_PATH = ROOT / "Project_Field_Guide.md"
CSS_PATH = ROOT / "scripts" / "print.css"
BUILD_DIR = ROOT / "build"
HTML_PATH = BUILD_DIR / "guide.html"
PDF_PATH = ROOT / "Project_Field_Guide.pdf"

FORBIDDEN_STRINGS = [
    "sandbox:",
    "HP-",
    "MGMT2107",
    "4myp4",
    "extracted line",
    "not recovered",
    "Bill's Travel",
    "seven-day trigger",
    "two named use cases",
    "In Word",
    "not verified",
    "instead of inventing",
    "do not invent",
    "merely",
    "BCE",
    "GRASP",
    "Mechanical Invariant",
    "Rolling-Wave",
    "Cockpit",
    "TCO",
    "p95",
    "idempotency",
    "choreography",
    "atomic",
    "REFERENCE EDITION",
    "$10,800",
    "$6,750",
]

DELIVERABLE_CODES = [
    "1.1", "1.2", "1.3", "2.1", "2.2",
    "3.1", "3.2", "3.3", "4.1", "4.2", "4.3",
    "5.1", "5.2", "5.3",
]

CHROME_PATHS = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]


def preflight_check(md_text: str) -> None:
    errors: list[str] = []

    # 1. Forbidden strings
    for s in FORBIDDEN_STRINGS:
        if s in md_text:
            errors.append(f"Forbidden string found in Markdown: {s!r}")

    # 2. Local image existence & XML validity
    img_refs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md_text)
    for rel in img_refs:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"Missing referenced asset: {rel}")
        elif p.suffix.lower() == ".svg":
            try:
                ET.fromstring(p.read_text(encoding="utf-8"))
            except ET.ParseError as exc:
                errors.append(f"Invalid SVG XML in {rel}: {exc}")

    # 3. Internal anchor integrity
    anchors = set(re.findall(r'<a id="([^"]+)">', md_text))
    links = re.findall(r"\]\(#([^)]+)\)", md_text)
    for target in sorted(set(links)):
        if target not in anchors:
            errors.append(f"Broken internal anchor link: #{target}")

    # 4. Required composition maps (1.1..5.3) & spatial locator strips (1.1..5.3)
    for code in DELIVERABLE_CODES:
        if f"assets/maps/{code}.svg" not in img_refs:
            errors.append(f"Deliverable {code} missing composition map reference")
        if f"assets/strips/{code}.svg" not in img_refs:
            errors.append(f"Deliverable {code} missing spatial locator strip reference")

    if errors:
        raise RuntimeError("Pre-flight checks failed:\n  - " + "\n  - ".join(errors))
    print(
        f"Pre-flight OK: {len(img_refs)} SVG refs valid, "
        f"{len(links)} internal links resolved, 0 forbidden strings."
    )


def inline_format(text: str) -> str:
    text = text.replace("<br>", "\x00BR\x00")
    text = html.escape(text, quote=False)
    text = text.replace("\x00BR\x00", "<br>")

    code_spans: list[str] = []

    def stash_code(m: re.Match[str]) -> str:
        idx = len(code_spans)
        code_spans.append(f"<code>{m.group(1)}</code>")
        return f"\x00CODE{idx}\x00"

    text = re.sub(r"`([^`]+)`", stash_code, text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{m.group(1)}</a>',
        text,
    )
    text = re.sub(
        r'(?<![">])(https?://[^\s<]+)',
        lambda m: f'<a href="{html.escape(m.group(1), quote=True)}">{m.group(1)}</a>',
        text,
    )
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    for idx, span in enumerate(code_spans):
        text = text.replace(f"\x00CODE{idx}\x00", span)
    return text


def render_svg_figure(alt: str, rel_path: str) -> str:
    svg_text = (ROOT / rel_path).read_text(encoding="utf-8").strip()
    if rel_path == "assets/cover.svg":
        return f'<div class="cover-page">\n{svg_text}\n</div>'
    if rel_path.startswith("assets/strips/"):
        return f'<figure class="svg-strip">\n{svg_text}\n</figure>'
    cap = f"<figcaption>{html.escape(alt)}</figcaption>" if alt and not rel_path.startswith("assets/maps/") else ""
    return f'<figure class="svg-fig">\n{svg_text}\n{cap}\n</figure>'


def md_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    in_stage = False
    in_deliverable = False
    deliv_count_in_stage = 0
    current_stage = 0
    in_ref = False

    def close_deliverable() -> None:
        nonlocal in_deliverable
        if in_deliverable:
            out.append("</article>")
            in_deliverable = False

    def close_stage() -> None:
        nonlocal in_stage
        close_deliverable()
        if in_stage:
            out.append("</section>")
            in_stage = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        m_anchor = re.match(r'^<a id="([^"]+)"></a>$', stripped)
        if m_anchor:
            aid = m_anchor.group(1)
            if aid.startswith("stage-"):
                close_stage()
                current_stage = int(aid.split("-")[1])
                deliv_count_in_stage = 0
                out.append(f'<section class="stage-section stage-{current_stage}" id="{aid}">')
                in_stage = True
            elif aid.startswith("d-"):
                close_deliverable()
                deliv_count_in_stage += 1
                cls = "deliverable-block first-in-stage" if deliv_count_in_stage == 1 else "deliverable-block"
                out.append(f'<article class="{cls}" id="{aid}">')
                in_deliverable = True
            elif aid == "reference-standards":
                close_stage()
                in_ref = True
                out.append(f'<section class="ref-section" id="{aid}">')
            else:
                out.append(f'<span id="{aid}"></span>')
            i += 1
            continue

        if stripped == "---":
            out.append("<hr/>")
            i += 1
            continue

        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if m_img:
            out.append(render_svg_figure(m_img.group(1), m_img.group(2)))
            i += 1
            continue

        if stripped.startswith("```"):
            code_lines: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(html.escape(lines[i]))
                i += 1
            i += 1
            out.append("<pre><code>" + "\n".join(code_lines) + "</code></pre>")
            continue

        m_h = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            out.append(f"<h{lvl}>{inline_format(m_h.group(2))}</h{lvl}>")
            i += 1
            continue

        if stripped.startswith(">"):
            bq_lines: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq_lines.append(lines[i].strip()[1:].lstrip())
                i += 1
            out.append('<blockquote class="summary-card">')
            ul_open = False
            for bl in bq_lines:
                if bl.startswith("- [ ] "):
                    if not ul_open:
                        out.append("<ul>")
                        ul_open = True
                    out.append(f'<li><span class="chk"></span>{inline_format(bl[6:])}</li>')
                else:
                    if ul_open:
                        out.append("</ul>")
                        ul_open = False
                    if bl:
                        out.append(f"<p>{inline_format(bl)}</p>")
            if ul_open:
                out.append("</ul>")
            out.append("</blockquote>")
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append("<table><thead><tr>" + "".join(f"<th>{inline_format(h)}</th>" for h in headers) + "</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>" + "".join(f"<td>{inline_format(c)}</td>" for c in r) + "</tr>")
            out.append("</tbody></table>")
            continue

        if re.match(r"^\d+\.\s+", stripped):
            out.append("<ol>")
            while i < len(lines):
                s = lines[i].strip()
                m_ol = re.match(r"^\d+\.\s+(.*)$", s)
                if m_ol:
                    item_parts = [inline_format(m_ol.group(1))]
                    i += 1
                    sub_bullets: list[str] = []
                    while i < len(lines) and re.match(r"^\s{2,}-\s+", lines[i]):
                        sub_bullets.append(re.sub(r"^\s+-\s+", "", lines[i]).strip())
                        i += 1
                    if sub_bullets:
                        item_parts.append("<ul>" + "".join(f"<li>{inline_format(sb)}</li>" for sb in sub_bullets) + "</ul>")
                    out.append("<li>" + "".join(item_parts) + "</li>")
                else:
                    break
            out.append("</ol>")
            continue

        if stripped.startswith("- "):
            cls = ' class="ref-list"' if in_ref else ""
            out.append(f"<ul{cls}>")
            while i < len(lines) and lines[i].strip().startswith("- "):
                out.append(f"<li>{inline_format(lines[i].strip()[2:])}</li>")
                i += 1
            out.append("</ul>")
            continue

        para_lines = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt == "---"
                or nxt.startswith("#")
                or nxt.startswith(">")
                or nxt.startswith("```")
                or nxt.startswith("|")
                or nxt.startswith("- ")
                or nxt.startswith("<a id=")
                or nxt.startswith("![")
                or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            para_lines.append(nxt)
            i += 1
        out.append("<p>" + inline_format(" ".join(para_lines)) + "</p>")

    close_stage()
    if in_ref:
        out.append("</section>")
    return "\n".join(out)


def find_browser() -> Path:
    for p in CHROME_PATHS:
        if p.exists():
            return p
    raise RuntimeError("No headless Chrome or Edge executable found.")


def build_pdf(html_path: Path, pdf_path: Path) -> None:
    browser = find_browser()
    with tempfile.TemporaryDirectory() as tmp_dir:
        cmd = [
            str(browser),
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--user-data-dir={tmp_dir}",
            f"--print-to-pdf={pdf_path}",
            html_path.resolve().as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if res.returncode != 0 or not pdf_path.exists():
            raise RuntimeError(
                f"Browser PDF print failed (rc={res.returncode}):\n{res.stdout}\n{res.stderr}"
            )


def main() -> None:
    md_text = MD_PATH.read_text(encoding="utf-8")
    preflight_check(md_text)

    css_text = CSS_PATH.read_text(encoding="utf-8")
    body_html = md_to_html(md_text)

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>Project Field Guide — Systems Analysis &amp; Design</title>
  <style>
{css_text}
  </style>
</head>
<body>
{body_html}
</body>
</html>
"""
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    HTML_PATH.write_text(full_html, encoding="utf-8")
    print(f"Wrote {HTML_PATH} ({HTML_PATH.stat().st_size} bytes)")

    build_pdf(HTML_PATH, PDF_PATH)
    print(f"Generated {PDF_PATH} ({PDF_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
