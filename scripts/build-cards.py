#!/usr/bin/env python3
"""Builds the static SVG cards in assets/. Edit the text below, then run:
   python3 scripts/build-cards.py
Section cards have a desktop and a mobile layout; project boxes are one
fixed size and wrap by themselves. Logos come from Devicon (MIT) and
Simple Icons (CC0)."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "Georgia, 'Times New Roman', serif"
BLUE, PURPLE, CYAN, SILVER = "#60a5fa", "#a78bfa", "#22d3ee", "#cbd5e1"
WHITE, MUTED = "#f8fafc", "#aab6ca"
DESK, MOB = 880, 420


def width(s, size, bold=False):
    """Approximate Georgia advance width, slightly generous so text never clips."""
    w = 0.0
    for c in s:
        if c in "ilI.,:;'|!": w += .30
        elif c in " fjrt()-/": w += .38
        elif c in "mwMW": w += .90
        elif c.isupper(): w += .72
        else: w += .56
    return w * size * (1.08 if bold else 1.0)


def wrap(s, size, maxw, bold=False):
    lines, cur = [], ""
    for word in s.split():
        t = (cur + " " + word).strip()
        if cur and width(t, size, bold) > maxw:
            lines.append(cur); cur = word
        else:
            cur = t
    return lines + [cur]


def text(x, y, s, size=15, fill=MUTED, bold=False, anchor="start", extra=""):
    weight = ' font-weight="bold"' if bold else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"'
            f'{weight} {extra}>{escape(s)}</text>')


def para(x, y, s, size, maxw, fill=MUTED, lh=1.5, bold=False):
    out = []
    for line in wrap(s, size, maxw, bold):
        out.append(text(x, y, line, size, fill, bold)); y += size * lh
    return "".join(out), y


def panel(x, y, w, h, accent, r=16):
    """Raised card: stacked shadow plates, gradient face, lit top edge."""
    return (f'<rect x="{x+7}" y="{y+9}" width="{w}" height="{h}" rx="{r}" fill="#020617" opacity=".55"/>'
            f'<rect x="{x+3}" y="{y+4}" width="{w}" height="{h}" rx="{r}" fill="{accent}" opacity=".28"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#face)" stroke="{accent}" stroke-opacity=".5"/>'
            f'<path d="M{x+r} {y+1.5}H{x+w-r}" stroke="#fff" stroke-opacity=".22" stroke-width="1.5"/>')


def cube(cx, cy, s, color):
    """Small isometric block."""
    h = s / 2
    return (f'<g stroke="{color}" stroke-width="1.2" stroke-linejoin="round">'
            f'<path d="M{cx} {cy-s}L{cx+s} {cy-h}L{cx} {cy}L{cx-s} {cy-h}Z" fill="{color}" fill-opacity=".55"/>'
            f'<path d="M{cx-s} {cy-h}L{cx} {cy}V{cy+s}L{cx-s} {cy+h}Z" fill="{color}" fill-opacity=".25"/>'
            f'<path d="M{cx+s} {cy-h}L{cx} {cy}V{cy+s}L{cx+s} {cy+h}Z" fill="{color}" fill-opacity=".10"/></g>')


def icon(kind, x, y, color):
    p = {
        "engine": "M6 8h28v24H6zM12 14h16v12H12zM12 2v6M20 2v6M28 2v6M12 32v6M20 32v6M28 32v6",
        "bench": "M4 36h32M8 36V22h6v14M18 36V8h6v28M28 36V16h6v20",
        "scale": "M20 5v30M10 35h20M6 10h28M6 10L1 23h10zM34 10l-5 13h10z",
        "data": "M6 9c0-7 28-7 28 0s-28 7-28 0v22c0 7 28 7 28 0V9M6 20c0 7 28 7 28 0",
        "code": "M13 10L3 20l10 10M27 10l10 10-10 10M23 6l-6 28",
        "net": "M20 6a3 3 0 1 0 .1 0M7 30a3 3 0 1 0 .1 0M33 30a3 3 0 1 0 .1 0M18 12L9 28M22 12l9 16M11 33h18",
        "spark": "M20 3l4 13 13 4-13 4-4 13-4-13-13-4 13-4z",
        "server": "M5 6h30v11H5zM5 23h30v11H5zM11 11.5h.1M11 28.5h.1M18 11.5h11M18 28.5h11",
        "cap": "M2 15l18-9 18 9-18 9zM10 20v9c6 6 14 6 20 0v-9M38 15v12",
        "term": "M3 7h34v26H3zM10 15l6 5-6 5M20 26h10",
        "mail": "M4 9h32v22H4zM4 10l16 13 16-13",
        "link": "M17 23l6-6M14 19l-5 5a6 6 0 0 0 8 8l5-5M26 21l5-5a6 6 0 0 0-8-8l-5 5",
    }[kind]
    return (f'<g transform="translate({x} {y})" fill="none" stroke="{color}" stroke-width="2.2" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></g>')


def svg(name, w, h, body, label, style=""):
    defs = ('<defs><linearGradient id="face" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#1b2540"/><stop offset=".55" stop-color="#111a2e"/>'
            '<stop offset="1" stop-color="#0b1120"/></linearGradient>'
            f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/>'
            f'<stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient></defs>')
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h:.0f}" viewBox="0 0 {w} {h:.0f}" '
        f'role="img" aria-label="{escape(label, {chr(34): "&quot;"})}" font-family="{FONT}">'
        f'{"<style>"+style+"</style>" if style else ""}{defs}{body}</svg>\n', encoding="utf-8")


LOGOS = json.loads((Path(__file__).parent / "logos.json").read_text())
PROJECTS = json.loads((Path(__file__).parent / "projects.json").read_text())


def hero(mobile):
    W, H = (MOB, 230) if mobile else (DESK, 250)
    b = panel(4, 4, W - 14, H - 16, BLUE, 22)
    base, cx = H - 14, W / 2 - 3
    for i in range(-6, 7):
        b += f'<path d="M{W/2+i*22} {base-60}L{W/2+i*(W/11)} {base-4}" stroke="{BLUE}" stroke-opacity=".13"/>'
    for dy in (60, 44, 26, 6):
        b += f'<path d="M14 {base-dy}H{W-22}" stroke="{PURPLE}" stroke-opacity=".14"/>'
    if mobile:
        b += cube(cx - 62, 62, 18, CYAN) + cube(cx, 50, 24, BLUE) + cube(cx + 62, 62, 18, PURPLE)
        b += text(cx, 128, "Deepesh Singh", 40, WHITE, True, "middle")
        b += text(cx, 164, "Computer Science and Engineering Student", 15.5, SILVER, True, "middle")
        b += text(cx, 190, "IIT Kharagpur", 16, CYAN, True, "middle")
    else:
        b += cube(92, 118, 34, CYAN) + cube(W - 98, 118, 34, PURPLE)
        b += text(cx, 108, "Deepesh Singh", 56, WHITE, True, "middle")
        b += text(cx, 156, "Computer Science and Engineering Student | IIT Kharagpur", 19, SILVER, True, "middle")
    svg(f"hero{'-m' if mobile else ''}.svg", W, H, b,
        "Deepesh Singh. Computer Science and Engineering Student | IIT Kharagpur")


def heading(slug, title, mobile):
    W = MOB if mobile else DESK
    size = 23 if mobile else 28
    b = panel(4, 6, W - 14, 58, PURPLE, 12) + cube(34, 37, 13, CYAN)
    b += text(60, 44, title, size, WHITE, True)
    b += f'<rect x="60" y="53" width="{width(title, size, True)*.55:.0f}" height="3" rx="1.5" fill="url(#accent)"/>'
    svg(f"h-{slug}{'-m' if mobile else ''}.svg", W, 78, b, title)


def cards(name, items, mobile, cols=2, label=""):
    """Grid of boxes: (icon, title, body, colour). Last odd box spans the row."""
    W = MOB if mobile else DESK
    cols = 1 if mobile else cols
    gap = 18
    cw = (W - 14 - gap * (cols - 1)) / cols
    b, y = "", 4
    rows = [items[i:i + cols] for i in range(0, len(items), cols)]
    for row in rows:
        rw = cw if len(row) == cols else W - 14
        heights = []
        for _, title, body, _c in row:
            t = wrap(title, 18, rw - 90, True)
            bl = sum(len(wrap(part, 14.5, rw - 40)) for part in body.split("\n"))
            heights.append(46 + max(0, len(t) - 1) * 23 + 26 + bl * 22 + 12)
        h = max(heights)
        for i, (ic, title, body, c) in enumerate(row):
            x = 4 + i * (cw + gap)
            b += panel(x, y, rw, h, c) + icon(ic, x + 18, y + 16, c)
            ty = y + 43
            for line in wrap(title, 18, rw - 90, True):
                b += text(x + 70, ty, line, 18, WHITE, True); ty += 23
            by = max(ty + 16, y + 80)
            for part in body.split("\n"):
                s, by = para(x + 20, by, part, 14.5, rw - 40)
                b += s
        y += h + gap
    svg(f"{name}{'-m' if mobile else ''}.svg", W, y, b,
        label or ". ".join(f"{t}: {d}".replace("\n", " ") for _, t, d, _c in items))


def mark(name, x, y, color):
    """A skill's logo on a light tile; skills without a logo get a small block."""
    if name:
        data = LOGOS[name]
        return (f'<rect x="{x}" y="{y}" width="34" height="34" rx="8" fill="#f1f5f9"/>'
                f'<image x="{x+5}" y="{y+5}" width="24" height="24" href="data:image/svg+xml;base64,{data}"/>')
    return (f'<rect x="{x}" y="{y}" width="34" height="34" rx="8" fill="#0b1120" stroke="{color}" stroke-opacity=".6"/>'
            + cube(x + 17, y + 17, 10, color))


def skills(mobile):
    W = MOB if mobile else DESK
    per = 2 if mobile else 4
    gap = 10
    tw = (W - 14 - 36 - gap * (per - 1)) / per
    b, y = "", 4
    for title, color, items in SKILLS:
        h = 52 + ((len(items) + per - 1) // per) * 56 + 6
        b += panel(4, y, W - 14, h, color) + text(22, y + 33, title, 18, WHITE, True)
        for i, (label, logo) in enumerate(items):
            x = 22 + (i % per) * (tw + gap)
            ty = y + 50 + (i // per) * 56
            b += (f'<rect x="{x}" y="{ty}" width="{tw}" height="46" rx="10" fill="#0d1526" '
                  f'stroke="{color}" stroke-opacity=".35"/>') + mark(logo, x + 7, ty + 6, color)
            size = 14
            while width(label, size) > tw - 54: size -= .5
            b += text(x + 49, ty + 28, label, size, SILVER)
        y += h + 18
    svg(f"skills{'-m' if mobile else ''}.svg", W, y, b,
        "Technical skills. " + ". ".join(f"{t}: {', '.join(n for n, _ in it)}" for t, _, it in SKILLS))


def project_box(repo, title, tag, color):
    """Small linked box, 270px wide, so three fit on desktop and one on a phone."""
    W, H = 270, 104
    lines = wrap(title, 15, 226, True)
    assert len(lines) <= 2, title
    assert width(tag, 11.5) <= 236, tag
    b = panel(4, 4, 254, 88, color, 12)
    for i, line in enumerate(lines):
        b += text(18, 31 + i * 19, line, 15, WHITE, True)
    b += text(18, 78, tag, 11.5, color) + text(244, 26, "\u2197", 14, SILVER, True, "end")
    svg(f"r/{repo.strip('-')}.svg", W, H, b, f"{title}. {tag}")


HEADINGS = {"about": "About Me", "skills": "Technical Skills", "projects": "Projects",
            "stats": "GitHub Dashboard", "cp": "Competitive Programming"}
CONTACT = [("github", "code", "GitHub", SILVER), ("linkedin", "link", "LinkedIn", BLUE),
           ("email", "mail", "Email", PURPLE), ("codeforces", "term", "Codeforces", CYAN)]
ABOUT = [
    ("cap", "Education", "IIT Kharagpur\nB.Tech and M.Tech dual degree in Computer Science and Engineering, final year", BLUE),
    ("spark", "Professional Interests", "AI, Machine Learning, Deep Learning, LLMs, Backend Engineering", PURPLE),
]
SKILLS = [
    ("Programming Languages", BLUE, [("Python", "python"), ("C++", "cpp"), ("C", "c"), ("Java", "java"),
        ("SQL", None), ("JavaScript", "javascript"), ("Bash", "bash")]),
    ("AI and Machine Learning", PURPLE, [("PyTorch", "pytorch"), ("TensorFlow", "tensorflow"), ("scikit-learn", "sklearn"),
        ("Hugging Face", "huggingface"), ("NLP", None), ("Deep Learning", None)]),
    ("Generative AI", CYAN, [("LLMs", None), ("RAG", None), ("LangChain", "langchain"), ("LangGraph", "langgraph"),
        ("Agentic AI", None), ("LLM Evaluation", None)]),
    ("Backend Development", BLUE, [("FastAPI", "fastapi"), ("REST APIs", None), ("AsyncIO", "python"), ("Node.js", "nodejs"),
        ("Express", "express"), ("PostgreSQL", "postgresql"), ("MongoDB", "mongodb"), ("Redis", "redis")]),
    ("Big Data and Infrastructure", CYAN, [("PySpark", "spark"), ("Apache Spark", "spark"), ("Delta Lake", None),
        ("Databricks", "databricks"), ("MLflow", "mlflow"), ("Docker", "docker"), ("AWS", "aws"), ("Git", "git")]),
    ("Systems and Performance", PURPLE, [("Linux", "linux"), ("CUDA", "nvidia"), ("RISC-V", "riscv"), ("gem5", None),
        ("Multithreading", None), ("TCP/UDP", None), ("epoll", None)]),
]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "r").mkdir(exist_ok=True)
    for m in (False, True):
        hero(m)
        for slug, title in HEADINGS.items():
            heading(slug, title, m)
        cards("about", ABOUT, m, label="About Deepesh: " + "; ".join(f"{t}: {d}" for _, t, d, _c in ABOUT))
        skills(m)
        cards("cp", [("code", "Codeforces Expert  |  1674",
                      "Handle: Deepesh_singh\nSelect this card to open the profile.", CYAN)], m)
    for slug, ic, label, c in CONTACT:
        b = panel(3, 3, 136, 78, c, 14) + icon(ic, 51, 11, c) + text(71, 70, label, 15, WHITE, True, "middle")
        svg(f"c-{slug}.svg", 150, 92, b, label)
    for _field, color, repos in PROJECTS:
        for repo, title, tag in repos:
            project_box(repo, title, tag, globals()[color])
