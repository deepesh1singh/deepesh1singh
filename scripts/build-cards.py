#!/usr/bin/env python3
"""Builds the static SVG cards in assets/. Edit the text below, then run:
   python3 scripts/build-cards.py
Each card has a desktop and a mobile layout."""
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


def hero(mobile):
    W, H = (MOB, 430) if mobile else (DESK, 340)
    b = panel(4, 4, W - 14, H - 16, BLUE, 22)
    # perspective floor
    base = H - 14
    for i in range(-6, 7):
        b += f'<path d="M{W/2+i*22} {base-70}L{W/2+i*(W/11)} {base-4}" stroke="{BLUE}" stroke-opacity=".13"/>'
    for dy in (70, 54, 34, 6):
        b += f'<path d="M14 {base-dy}H{W-22}" stroke="{PURPLE}" stroke-opacity=".14"/>'
    typed = ["LLM inference and agentic AI", "Scalable backend and data systems", "Machine learning research"]
    if mobile:
        cx = W / 2 - 3
        b += cube(cx - 62, 66, 18, CYAN) + cube(cx, 54, 24, BLUE) + cube(cx + 62, 66, 18, PURPLE)
        b += text(cx, 132, "Deepesh Singh", 40, WHITE, True, "middle")
        b += text(cx, 164, "Computer Science Engineer", 17, SILVER, True, "middle")
        b += text(cx, 188, "AI/ML Engineer | Software Developer", 16, SILVER, False, "middle")
        b += text(cx, 218, "IIT Kharagpur", 16, CYAN, True, "middle")
        ty, tsize = 256, 17
        for i, l in enumerate(["I build and benchmark systems, from",
                               "transformer inference to lakehouse",
                               "pipelines and concurrent services."]):
            b += text(cx, 298 + i * 23, l, 15, MUTED, False, "middle")
    else:
        cx = 46
        b += text(cx, 92, "Deepesh Singh", 54, WHITE, True)
        b += text(cx, 130, "Computer Science Engineer | AI/ML Engineer | Software Developer", 17, SILVER, True)
        b += text(cx, 160, "IIT Kharagpur", 17, CYAN, True)
        ty, tsize = 205, 21
        b += text(cx, 252, "I build and benchmark systems, from transformer inference", 15)
        b += text(cx, 275, "to lakehouse pipelines and concurrent services.", 15)
        b += cube(742, 108, 54, BLUE) + cube(688, 201, 40, CYAN) + cube(795, 205, 40, PURPLE)
    # typing effect: one line at a time, revealed by a widening clip
    for i, t in enumerate(typed):
        tw = width(t, tsize, True)
        x = (W / 2 - 3 - tw / 2) if mobile else 46
        b += (f'<g class="t t{i}"><clipPath id="c{i}"><rect x="{x}" y="{ty-tsize-4}" width="{tw+12}" height="{tsize+14}">'
              f'<animate attributeName="width" dur="12s" repeatCount="indefinite" '
              f'values="0;0;{tw+12};{tw+12}" keyTimes="0;{i/3:.4f};{i/3+.12:.4f};1"/></rect></clipPath>'
              f'<g clip-path="url(#c{i})">{text(x, ty, t, tsize, "url(#accent)", True)}</g></g>')
    css = (".t{opacity:0;animation:s 12s steps(1) infinite}.t1{animation-delay:4s}.t2{animation-delay:8s}"
           ".t0{animation-delay:0s}@keyframes s{0%{opacity:1}33.33%{opacity:0}100%{opacity:0}}"
           "@media (prefers-reduced-motion:reduce){.t{animation:none}.t0{opacity:1}}")
    svg(f"hero{'-m' if mobile else ''}.svg", W, H, b,
        "Deepesh Singh, Computer Science Engineer, AI/ML Engineer and Software Developer, IIT Kharagpur", css)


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


def project(slug, ic, title, kind, desc, metrics, stack, color, mobile):
    W = MOB if mobile else DESK
    inner = W - 14
    title_lines = wrap(title, 21 if mobile else 25, inner - 110, True)
    b, y = "", 40
    for line in title_lines:
        b += text(90, y, line, 21 if mobile else 25, WHITE, True); y += 29
    b += text(90, y - 4, kind, 13, color, True)
    y = max(y + 30, 108)
    s, y = para(26, y, desc, 15, inner - 46, SILVER)
    b += s
    y += 6
    per = 2 if mobile else len(metrics)
    gap = 12
    mw = (inner - 40 - gap * (per - 1)) / per
    for i, (num, cap) in enumerate(metrics):
        x = 24 + (i % per) * (mw + gap)
        my = y + (i // per) * 96
        span = mw
        if mobile and i == len(metrics) - 1 and len(metrics) % 2:
            span = inner - 40
        b += panel(x, my, span, 78, color, 10)
        fs = 27
        while width(num, fs, True) > span - 16: fs -= 1
        b += text(x + span / 2, my + 37, num, fs, WHITE, True, "middle")
        for j, line in enumerate(wrap(cap, 12, span - 12)[:2]):
            b += text(x + span / 2, my + 56 + j * 14, line, 12, MUTED, False, "middle")
    y += ((len(metrics) + per - 1) // per) * 96 + 14
    s, y = para(26, y, stack, 13.5, inner - 46, color, bold=True)
    b += s + text(inner - 16, y + 8, "View repository →", 14, WHITE, True, "end")
    H = y + 34
    face = panel(4, 4, inner, H - 16, color, 18) + icon(ic, 30, 24, color)
    svg(f"p-{slug}{'-m' if mobile else ''}.svg", W, H, face + b,
        f"{title}. {desc} " + "; ".join(f"{n} {c}" for n, c in metrics))


SKILLS = [
    ("code", "Programming Languages", "Python, C++, C, Java, SQL, JavaScript, Bash", BLUE),
    ("net", "AI and Machine Learning", "PyTorch, TensorFlow, scikit-learn, Hugging Face, NLP, Deep Learning", PURPLE),
    ("spark", "Generative AI", "LLMs, RAG, LangChain, LangGraph, Agentic AI, LLM Evaluation", CYAN),
    ("server", "Backend Development", "FastAPI, REST APIs, AsyncIO, Node.js, Express, PostgreSQL, MongoDB, Redis", BLUE),
    ("data", "Big Data and Infrastructure", "PySpark, Apache Spark, Delta Lake, Databricks, MLflow, Docker, AWS, Git", CYAN),
    ("term", "Systems and Performance", "Linux, multithreading, TCP/UDP, epoll, CUDA profiling, gem5, RISC-V", PURPLE),
]
ABOUT = [
    ("cap", "Education", "IIT Kharagpur\nB.Tech and M.Tech dual degree in Computer Science and Engineering, final year", BLUE),
    ("spark", "Professional Interests", "AI, Machine Learning, Deep Learning, LLMs, Backend Engineering", PURPLE),
    ("scale", "Research Interests", "Neuro-symbolic AI, Cryptanalysis, LLM Evaluation", CYAN),
    ("server", "Engineering Interests", "Distributed Systems, Data Engineering, Scalable Infrastructure", BLUE),
    ("code", "Competitive Programming", "Codeforces Expert, rating 1674", PURPLE),
]
RESEARCH = [
    ("scale", "M.Tech Project: Legal Reasoning",
     "IIT Kharagpur, Autumn 2026-27\nSupervisor: Prof. Sourangshu Bhattacharya\nNeuro-symbolic rule generation from US tax statutes, with an LLM-as-a-judge study.", PURPLE),
    ("net", "B.Tech Project II: ML Cryptanalysis",
     "IIT Kharagpur\nApplication of machine learning in cryptanalysis: CNN-LSTM differential distinguishers for reduced-round lightweight ciphers.", CYAN),
    ("engine", "Systems Engineering Projects",
     "LLM serving, a concurrent key-value store, a limit order book engine and a reliable transport layer over UDP.", BLUE),
    ("code", "Problem Solving",
     "Codeforces Expert, rating 1674\nData structures, algorithm design and complexity analysis.", PURPLE),
]
PROJECTS = [
    ("llm", "engine", "LLM Inference Engine", "MODEL SERVING  |  GPU OPTIMIZATION",
     "GPT-2 implemented from scratch in PyTorch, with KV caching, paged memory, continuous batching and FastAPI and asyncio serving.",
     [("2.22×", "decode speedup at 1,000 tokens"), ("118×", "batched throughput"), ("8.7×", "less KV cache memory"), ("11.1×", "system throughput")],
     "PyTorch  ·  CUDA  ·  FastAPI  ·  asyncio", CYAN),
    ("vllm", "bench", "vLLM vs Transformers Benchmark", "LLM PERFORMANCE RESEARCH",
     "A reproducible framework measuring latency, throughput, memory, power and energy across static and continuous batching.",
     [("2.73×", "vLLM output throughput, mixed prompts"), ("5.3%", "padding, down from 57.8%"), ("1.3%", "streaming instrumentation overhead")],
     "PyTorch  ·  Transformers  ·  vLLM  ·  NVIDIA GPU", BLUE),
    ("legal", "scale", "Legal Document Verification", "NEURO-SYMBOLIC AI  |  LEGAL NLP",
     "A three-stage pipeline that turns tax statutes into variables, predicates and rules, judged against 190 gold rules taken from Prolog.",
     [("193", "variables"), ("153", "predicates"), ("108", "generated rules"), ("1,091", "judged rule pairs")],
     "Python  ·  Prolog  ·  Qwen3-8B  ·  LLM-as-a-judge", PURPLE),
    ("bigdata", "data", "Scalable Big Data Analytics and AI Platform", "DISTRIBUTED DATA  |  LAKEHOUSE",
     "A Databricks pipeline over Yelp reviews with a medallion architecture, sentiment models and a LangChain tool-calling agent.",
     [("700K", "Yelp reviews"), ("4.2×", "workload speedup"), ("0.935", "sentiment ROC-AUC")],
     "PySpark  ·  Delta Lake  ·  Databricks  ·  MLflow  ·  LangChain", CYAN),
]
HEADINGS = {"about": "About Me", "skills": "Technical Skills", "projects": "Featured Projects",
            "stats": "GitHub Dashboard", "cp": "Competitive Programming",
            "research": "Experience and Research", "contact": "Contact"}
CONTACT = [("github", "code", "GitHub", SILVER), ("linkedin", "link", "LinkedIn", BLUE),
           ("email", "mail", "Email", PURPLE), ("codeforces", "term", "Codeforces", CYAN),
           ("portfolio", "spark", "Portfolio", BLUE)]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for m in (False, True):
        hero(m)
        for slug, title in HEADINGS.items():
            heading(slug, title, m)
        cards("about", ABOUT, m, label="About Deepesh: " + "; ".join(f"{t}: {d}" for _, t, d, _c in ABOUT))
        cards("skills", SKILLS, m)
        cards("research", RESEARCH, m)
        cards("cp", [("code", "Codeforces Expert  |  1674",
                      "Handle: deepesh1singh\nAlgorithmic problem solving with strong fundamentals in data structures and algorithms. Select this card to open the profile.", CYAN)], m)
        for p in PROJECTS:
            project(*p, m)
    for slug, ic, label, c in CONTACT:
        b = panel(3, 3, 136, 78, c, 14) + icon(ic, 51, 11, c) + text(71, 70, label, 15, WHITE, True, "middle")
        svg(f"c-{slug}.svg", 150, 92, b, label)
    print(len(list(OUT.glob("*.svg"))), "svg files")
