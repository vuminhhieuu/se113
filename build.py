#!/usr/bin/env python3
"""
SE113 — Build pipeline cho index.html

Pipeline:
    ON_TAP_KIEM_CHUNG_PHAN_MEM.md            ─►  STUDY_HTML block
    QUIZ_SET_1..4_*.md                       ─►  set1..set4 inside QUIZZES
    data/set5.js (curated trilingual block)  ─►  set5 inside QUIZZES
    data/glossary.json                       ─►  GLOSSARY block
                                              │
                                              ▼
                                        index.html (in-place)

Usage:  python3 build.py

Yêu cầu: Python 3.8+, không cần lib ngoài.
Idempotent: chạy lại không làm thay đổi nếu source không đổi.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
INDEX_HTML = ROOT / "index.html"
STUDY_DIR = ROOT / "src" / "study"
GLOSSARY_DIR = ROOT / "src" / "glossary"


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║  1. MARKDOWN → HTML  (tối giản, đủ cho style hiện tại của se113)        ║
# ╚══════════════════════════════════════════════════════════════════════════╝

def _slug(text: str) -> str:
    """Sinh anchor id từ tiêu đề (giữ dấu Việt nếu muốn — ở đây ascii hoá)."""
    text = text.lower()
    repl = {"à": "a", "á": "a", "ả": "a", "ã": "a", "ạ": "a",
            "ă": "a", "ằ": "a", "ắ": "a", "ẳ": "a", "ẵ": "a", "ặ": "a",
            "â": "a", "ầ": "a", "ấ": "a", "ẩ": "a", "ẫ": "a", "ậ": "a",
            "è": "e", "é": "e", "ẻ": "e", "ẽ": "e", "ẹ": "e",
            "ê": "e", "ề": "e", "ế": "e", "ể": "e", "ễ": "e", "ệ": "e",
            "ì": "i", "í": "i", "ỉ": "i", "ĩ": "i", "ị": "i",
            "ò": "o", "ó": "o", "ỏ": "o", "õ": "o", "ọ": "o",
            "ô": "o", "ồ": "o", "ố": "o", "ổ": "o", "ỗ": "o", "ộ": "o",
            "ơ": "o", "ờ": "o", "ớ": "o", "ở": "o", "ỡ": "o", "ợ": "o",
            "ù": "u", "ú": "u", "ủ": "u", "ũ": "u", "ụ": "u",
            "ư": "u", "ừ": "u", "ứ": "u", "ử": "u", "ữ": "u", "ự": "u",
            "ỳ": "y", "ý": "y", "ỷ": "y", "ỹ": "y", "ỵ": "y", "đ": "d"}
    text = "".join(repl.get(c, c) for c in text)
    text = re.sub(r"[^a-z0-9\s\-]", "", text)
    text = re.sub(r"\s+", "-", text.strip())
    return text or "section"


def _esc_html(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _inline(text: str) -> str:
    """Inline MD → HTML: bold / italic / code / link.
    Code spans first to avoid further parsing inside them.
    """
    # Code spans `...`
    placeholders = []

    def _stash_code(m):
        placeholders.append("<code>" + _esc_html(m.group(1)) + "</code>")
        return f"\x00CODE{len(placeholders)-1}\x00"

    text = re.sub(r"`([^`]+)`", _stash_code, text)
    # HTML escape the rest (so `<` in user text becomes `&lt;`)
    text = _esc_html(text)
    # Restore code
    for i, code in enumerate(placeholders):
        text = text.replace(f"\x00CODE{i}\x00", code)
    # Bold then italic
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*(?!\s)(.+?)\*(?!\*)", r"<em>\1</em>", text)
    # Links [text](url)
    text = re.sub(r"\[(.+?)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    return text


def md_to_html(md: str) -> str:
    """Render markdown → HTML. Hỗ trợ: H1-H6, p, ul/ol, table (GFM),
    blockquote, code fence, hr, mermaid via ```mermaid, GitHub alerts.
    Mục đích: render ON_TAP.md cho STUDY_HTML.
    """
    lines = md.split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Fenced code block ```lang ... ```
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # closing fence
            code = "\n".join(code_lines)
            cls = f' class="language-{lang}"' if lang else ""
            out.append(f"<pre><code{cls}>{_esc_html(code)}</code></pre>")
            continue

        # Horizontal rule
        if re.match(r"^---+\s*$", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Headings — auto-id for H3 (used by TOC sub-nav)
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", stripped)
        if m:
            level = len(m.group(1))
            title = _inline(m.group(2))
            if level == 3:
                # H3 IDs (subsection anchors used by TOC)
                # Strip HTML tags & emoji for id
                raw = re.sub(r"<[^>]+>", "", title)
                raw = re.sub(r"[^\w\s\-]", "", raw, flags=re.UNICODE)
                sid = _slug(raw)
                out.append(f'<h3 id="{sid}">{title}</h3>')
            else:
                out.append(f"<h{level}>{title}</h{level}>")
            i += 1
            continue

        # Table — GFM style
        if "|" in line and i + 1 < n and re.match(r"^\s*\|?[\s\-:|]+\|?\s*$", lines[i + 1]):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2  # skip separator
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            tbl = ["<table><thead><tr>"]
            for h in header:
                tbl.append(f"<th>{_inline(h)}</th>")
            tbl.append("</tr></thead><tbody>")
            for row in rows:
                tbl.append("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in row) + "</tr>")
            tbl.append("</tbody></table>")
            out.append("".join(tbl))
            continue

        # Blockquote (handle [!NOTE] etc)
        if stripped.startswith("> "):
            block = []
            while i < n and lines[i].lstrip().startswith(">"):
                block.append(lines[i].lstrip().lstrip(">").lstrip())
                i += 1
            inner = "\n".join(block)
            # Detect GitHub alert
            m = re.match(r"^\[!(NOTE|TIP|WARNING|CAUTION|IMPORTANT)\]\s*\n?(.*)", inner, re.S)
            if m:
                kind = m.group(1).lower()
                body_md = m.group(2).strip()
                body_html = md_to_html(body_md) if body_md else ""
                svgs = {
                    "note": '<svg class="icon icon-sm" viewBox="0 0 24 24" style="color:var(--accent); margin-right:0.3rem;"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>',
                    "tip": '<svg class="icon icon-sm" viewBox="0 0 24 24" style="color:var(--teal); margin-right:0.3rem;"><path d="M9 21h6v-1H9v1zm3-19C9.14 2 7 4.14 7 7c0 1.94.9 3.65 2.29 4.76a4.8 4.8 0 0 1 1.71 3.24h2c0-1.63.63-3.15 1.71-4.24A4.97 4.97 0 0 0 17 7c0-2.86-2.14-5-5-5z"/></svg>',
                    "warning": '<svg class="icon icon-sm" viewBox="0 0 24 24" style="color:var(--warning); margin-right:0.3rem;"><path d="m12 5 9 14H3L12 5z"/></svg>',
                    "caution": '<svg class="icon icon-sm" viewBox="0 0 24 24" style="color:var(--danger); margin-right:0.3rem;"><path d="M7.86 2h8.28L22 7.86v8.28L16.14 22H7.86L2 16.14V7.86L7.86 2zM12 8v4M12 16h.01"/></svg>',
                    "important": '<svg class="icon icon-sm" viewBox="0 0 24 24" style="color:var(--accent); margin-right:0.3rem;"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>'
                }
                labels = {"note": "Ghi chú", "tip": "Mẹo", "warning": "Lưu ý", "caution": "Cảnh báo", "important": "Quan trọng"}
                icon_svg = svgs[kind]
                label = labels[kind]
                out.append(f'<div class="gh-alert {kind}"><div class="gh-alert-title">{icon_svg}{label}</div>{body_html}</div>')
            else:
                out.append(f"<blockquote>{md_to_html(inner)}</blockquote>")
            continue

        # Unordered list
        if re.match(r"^\s*[-*]\s+", line):
            items = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]))
                i += 1
            out.append("<ul>" + "".join(f"<li>{_inline(it)}</li>" for it in items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\s*\d+\.\s+", line):
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]))
                i += 1
            out.append("<ol>" + "".join(f"<li>{_inline(it)}</li>" for it in items) + "</ol>")
            continue

        # Empty line
        if not stripped:
            i += 1
            continue

        # Paragraph (consume contiguous lines)
        para = [line]
        i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s|[-*]\s|\d+\.\s|>|\|\s|```|---)", lines[i]):
            para.append(lines[i])
            i += 1
        out.append(f"<p>{_inline(' '.join(p.strip() for p in para))}</p>")

    return "\n".join(out)


def build_study_html(md_paths: list[Path]) -> str:
    """Build STUDY_HTML từ danh sách các file Markdown ôn tập trong src/study/."""
    out_blocks: list[str] = []

    for md_path in md_paths:
        md_text = md_path.read_text(encoding="utf-8")
        if not md_text.strip():
            continue

        # Split into top-level sections by `## ` at the start of a line
        parts = re.split(r"(?m)^## ", md_text)
        intro = parts[0]
        sections = parts[1:]

        # Render intro if present and not empty
        if intro.strip():
            intro_html = md_to_html(intro)
            out_blocks.append(intro_html)

        # Mapping label → anchor: PHẦN 0..11, KHUYẾN NGHỊ → "khuyen-nghi"
        for sec in sections:
            first_line = sec.split("\n", 1)[0]
            m = re.match(r"PHẦN\s+(\d+)[^\n]*", first_line)
            if m:
                n = m.group(1)
                sid = f"phan-{n}"
                # Short title for data-toc
                toc_title = f"Phần {n} — " + _extract_short_title(first_line, n)
            else:
                sid = _slug(first_line)
                toc_title = first_line.strip()
            body_md = "## " + sec
            body_html = md_to_html(body_md)
            out_blocks.append(f'<section id="{sid}" data-toc="{_esc_html(toc_title)}">\n{body_html}\n</section>')

    return "\n\n".join(out_blocks)


def _extract_short_title(first_line: str, n: str) -> str:
    """Rút gọn tiêu đề Phần cho sidebar TOC."""
    # Remove "PHẦN N — " prefix
    rest = re.sub(rf"^PHẦN\s+{n}\s*[—-]?\s*", "", first_line).strip()
    # Drop trailing lecture refs
    rest = re.sub(r"\s*[—-]\s*Lec\s*\d+.*$", "", rest, flags=re.IGNORECASE)
    # Truncate
    if len(rest) > 38:
        rest = rest[:35] + "…"
    return rest


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║  2. QUIZ_SET_*.md → JS object literal                                   ║
# ╚══════════════════════════════════════════════════════════════════════════╝

def parse_front_matter(text: str) -> tuple[dict, str]:
    """Parse YAML-like Front Matter block at the start of the markdown.
    Returns (meta_dict, remaining_text)
    """
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return {}, text
    
    meta_block = m.group(1)
    meta = {}
    for line in meta_block.split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
            
    return meta, text[m.end():]


def parse_quiz_md(path: Path) -> dict:
    """Parse 1 file QUIZ_SET_*.md → {key, title, subtitle, topics, questions}."""
    text = path.read_text(encoding="utf-8")

    meta, content_text = parse_front_matter(text)

    # Split into question blocks by `### Qn.`
    chunks = re.split(r"(?m)^### Q(\d+)\.\s*$", content_text)
    # chunks[0] = preamble; then alternating (num, body)
    questions: list[dict] = []
    i = 1
    while i + 1 < len(chunks):
        qnum = int(chunks[i])
        body = chunks[i + 1]
        q = _parse_question_block(body, qnum)
        if q:
            questions.append(q)
        i += 2

    # Parse topic distribution table at end
    topics = _parse_topic_table(content_text, len(questions))

    return {
        "key": meta.get("key", path.stem),
        "title": meta.get("title", ""),
        "subtitle": meta.get("subtitle", ""),
        "topics": topics,
        "questions": questions
    }
def _parse_question_block(body: str, qnum: int) -> dict | None:
    """Parse 1 question block trong QUIZ_SET_*.md format se113."""
    # Stop at next ### Qn or --- followed by next ### Qn or end of section (## or end)
    body = re.split(r"(?m)^---\s*$", body)[0]

    jp_m = re.search(r"^\*\*【日本語】\*\*\s*(.+?)$", body, re.M)
    en_m = re.search(r"^\*\*【English】\*\*\s*(.+?)$", body, re.M)
    if not (jp_m and en_m):
        return None
    jp = jp_m.group(1).strip()
    en = en_m.group(1).strip()

    # Options A) ... / ...
    opts = []
    for letter in "ABCD":
        om = re.search(rf"^{letter}\)\s*(.+?)$", body, re.M)
        if not om:
            return None
        raw = om.group(1).strip()
        # Split "JP / EN" — split at last " / " separator that has JP on left
        if " / " in raw:
            jp_part, en_part = raw.split(" / ", 1)
        else:
            jp_part = en_part = raw
        opts.append({"jp": jp_part.strip(), "en": en_part.strip()})

    # Answer
    am = re.search(r"答え\s*/\s*Answer:\s*([A-D])", body)
    if not am:
        return None
    correct = "ABCD".index(am.group(1))

    # Vietnamese explanation
    em = re.search(r"\*\*Giải thích[^*]*\*\*\s*(.+)", body, re.S)
    explain = em.group(1).strip() if em else ""
    # Trim trailing separators
    explain = re.sub(r"\n*---\s*$", "", explain).strip()
    # MD → HTML for explanation (bold/italic/code)
    explain_html = _inline_for_explain(explain)

    return {
        "jp": jp, "en": en, "options": opts,
        "correct": correct, "topic": "",  # topic filled later from table
        "explain": explain_html
    }


def _inline_for_explain(text: str) -> str:
    """Convert MD explain to inline HTML (bold/italic/code/lists)."""
    # Convert simple lists
    lines = text.split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^\s*\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip())
                i += 1
            out.append("<ol>" + "".join(f"<li>{_inline(x)}</li>" for x in items) + "</ol>")
            continue
        if re.match(r"^\s*[-*]\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]).strip())
                i += 1
            out.append("<ul>" + "".join(f"<li>{_inline(x)}</li>" for x in items) + "</ul>")
            continue
        if line.strip():
            out.append(_inline(line.strip()))
        i += 1
    return " ".join(out)


def _parse_topic_table(text: str, total_q: int) -> dict:
    """Parse the topic distribution table at the bottom of a quiz file.

    Returns {topic: [question_indices_1_based]}
    """
    # Look for "## PHÂN BỐ" then a markdown table
    m = re.search(r"## PHÂN BỐ[^\n]*\n(.*?)$", text, re.S)
    if not m:
        # Fallback: lump all as "Tổng hợp"
        return {"Tổng hợp": list(range(1, total_q + 1))}
    block = m.group(1)
    rows = re.findall(r"^\|\s*([^|]+?)\s*\|\s*\d+\s*\|\s*([^|]+?)\s*\|", block, re.M)
    topics: dict[str, list[int]] = {}
    for topic, qrange in rows:
        topic = topic.strip()
        # Skip header / separator rows
        if topic.lower() in ("chủ đề", "topic", "---") or topic.startswith("-"):
            continue
        # Extract Q numbers — e.g. "Q1, Q2, Q20-Q22"
        nums = re.findall(r"Q(\d+)", qrange)
        topics[topic] = sorted(int(x) for x in nums)
    return topics or {"Tổng hợp": list(range(1, total_q + 1))}


def js_str(s: str) -> str:
    return '"' + (s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")) + '"'


def render_set_js(set_key: str, set_data: dict, title: str, subtitle: str) -> str:
    """Render parsed set → JS object literal in current se113 schema."""
    questions = set_data["questions"]
    topics = set_data["topics"]

    # Fill `topic` per question by looking up topics map
    q_to_topic = {}
    for topic, idxs in topics.items():
        for idx in idxs:
            q_to_topic[idx] = topic
    for i, q in enumerate(questions, start=1):
        if not q["topic"]:
            q["topic"] = q_to_topic.get(i, "Tổng hợp")

    out: list[str] = []
    out.append(f"  {set_key}: {{")
    out.append(f"    title: {js_str(title)},")
    out.append(f"    subtitle: {js_str(subtitle)},")
    out.append("    topics: {")
    for topic, idxs in topics.items():
        out.append(f'      {js_str(topic)}: [{",".join(str(x) for x in idxs)}],')
    out.append("    },")
    out.append("    questions: [")
    for q in questions:
        opts = "[" + ",".join(
            "{jp:" + js_str(o["jp"]) + ",en:" + js_str(o["en"]) + "}"
            for o in q["options"]
        ) + "]"
        out.append(
            "      {jp:" + js_str(q["jp"])
            + ",en:" + js_str(q["en"])
            + ",options:" + opts
            + ",correct:" + str(q["correct"])
            + ",topic:" + js_str(q["topic"])
            + ",explain:" + js_str(q["explain"]) + "},"
        )
    out.append("    ]")
    out.append("  }")
    return "\n".join(out)


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║  3. GLOSSARY: JSON → JS literal                                          ║
# ╚══════════════════════════════════════════════════════════════════════════╝

def render_glossary_js(paths: list[Path]) -> tuple[str, int]:
    merged_data = []
    for path in paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                merged_data.extend(data)
            elif isinstance(data, dict):
                merged_data.append(data)
        except Exception as e:
            print(f"  [WARNING] Lỗi đọc tệp glossary {path.name}: {e}")

    # Sắp xếp thuật ngữ theo bảng chữ cái tiếng Anh (case-insensitive)
    merged_data.sort(key=lambda x: x.get("en", "").strip().lower())

    out = ["const GLOSSARY = ["]
    for e in merged_data:
        out.append(
            "  {en:" + js_str(e.get("en", ""))
            + ",ja:" + js_str(e.get("ja", ""))
            + ",romaji:" + js_str(e.get("romaji", ""))
            + ",vi:" + js_str(e.get("vi", ""))
            + ",def:" + js_str(e.get("def", "")) + "},"
        )
    out.append("];")
    return "\n".join(out), len(merged_data)


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║  4. WRITE INTO index.html  — thay khối dữ liệu in-place                 ║
# ╚══════════════════════════════════════════════════════════════════════════╝

def replace_block(html: str, start_marker: str, end_marker: str, new_body: str, name: str) -> str:
    """Find `<start_marker>...<end_marker>` (exclusive bounds) and replace inner."""
    si = html.find(start_marker)
    if si < 0:
        raise RuntimeError(f"[{name}] start marker not found: {start_marker!r}")
    se = si + len(start_marker)
    ei = html.find(end_marker, se)
    if ei < 0:
        raise RuntimeError(f"[{name}] end marker not found: {end_marker!r}")
    return html[:se] + new_body + html[ei:]


def build():
    if not INDEX_HTML.exists():
        sys.exit(f"index.html không tồn tại tại {INDEX_HTML}")

    html = INDEX_HTML.read_text(encoding="utf-8")

    # --- 1) STUDY_HTML từ src/study/*.md (tự động gom tất cả tệp markdown ôn tập)
    study_paths = sorted(STUDY_DIR.glob("*.md"))
    if not study_paths:
        sys.exit(f"Không tìm thấy tệp markdown tài liệu ôn tập nào trong {STUDY_DIR}")
    study_html = build_study_html(study_paths)
    # Escape cho JS template literal: \  →  \\,  `  →  \`,  ${  →  \${
    # (LaTeX dùng \frac etc nên phải double-escape backslash)
    escaped_study = (study_html
                     .replace("\\", "\\\\")
                     .replace("`", "\\`")
                     .replace("${", "\\${"))
    html = replace_block(
        html,
        "const STUDY_HTML = `\n",
        "\n`;",
        escaped_study,
        "STUDY_HTML",
    )
    print(f"  ✓ STUDY_HTML: {len(study_html)} ký tự ({len(escaped_study)} sau escape) từ {len(study_paths)} tệp")

    # --- 2) QUIZZES từ src/quizzes/*.md (tự động gom toàn bộ đề thi)
    quizzes_dir = ROOT / "src" / "quizzes"
    set_blocks: list[str] = []
    
    quiz_paths = sorted(quizzes_dir.glob("*.md"))
    for path in quiz_paths:
        data = parse_quiz_md(path)
        key = data["key"]
        block = render_set_js(key, data, data["title"], data["subtitle"])
        set_blocks.append(block)
        print(f"  ✓ {key} ({path.name}): {len(data['questions'])} câu, {len(data['topics'])} chủ đề")

    quizzes_body = "\n" + ",\n".join(set_blocks) + "\n"
    html = replace_block(
        html,
        "const QUIZZES = {",
        "\n};",
        quizzes_body,
        "QUIZZES",
    )

    # --- 3) GLOSSARY từ src/glossary/*.json (tự động gộp thuật ngữ và sắp xếp alphabet)
    glossary_paths = sorted(GLOSSARY_DIR.glob("*.json"))
    if glossary_paths:
        gloss_js, total_gloss = render_glossary_js(glossary_paths)
        # Replace between "const GLOSSARY = [" and "];" — full statement
        html = replace_block(
            html,
            "const GLOSSARY = [",
            "];",
            gloss_js[len("const GLOSSARY = ["):-len("];")],
            "GLOSSARY",
        )
        print(f"  ✓ GLOSSARY: {total_gloss} thuật ngữ từ {len(glossary_paths)} tệp")

    # --- 4) Write back
    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"\n[OK] Đã build vào {INDEX_HTML.name} — tổng {len(html)} bytes")


if __name__ == "__main__":
    print(f"[BUILD] SE113 build — đang build {INDEX_HTML.name}")
    build()
