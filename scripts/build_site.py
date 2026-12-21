#!/usr/bin/env python3
"""Build the study site: one self-contained HTML file from every topic note.

Usage:  python3 scripts/build_site.py
Output: site/index.html + site/vendor/mermaid.min.js (open index.html in any browser, works offline)

Re-run after editing or adding any .md file.
Topic order and parts come from scripts/outline.json: add new files there.
"""
import base64
import os
import json
import re
import shutil
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "scripts" / "site_template.html"
MARKED = ROOT / "scripts" / "vendor" / "marked.umd.js"
OUT = ROOT / "site" / "index.html"
OUTLINE = ROOT / "scripts" / "outline.json"

# Display name, icon, accent hue, exam priority for each subject folder number.
META = {
    "01": ("Fundamentals of Computers", "🖥️", 215, "high"),
    "02": ("ICT: World & Bangladesh", "🌏", 160, "low"),
    "03": ("Operating Systems, Linux & Virtualization", "🐧", 35, "high"),
    "04": ("Web Development & MS Office", "🧩", 280, "medium"),
    "05": ("Data Communication & Networking", "📡", 195, "high"),
    "06": ("Digital Electronics & Logic Design", "🔌", 135, "high"),
    "07": ("AI, Machine Learning & Robotics", "🤖", 300, "low"),
    "08": ("Big Data, IoT, Cloud & Data Center", "☁️", 200, "medium"),
    "09": ("Programming: C, C++, Java, Python", "💻", 250, "high"),
    "10": ("Data Structures & Algorithms", "🌳", 100, "medium"),
    "11": ("Database Management System", "🗄️", 20, "high"),
    "12": ("Compiler & Automata Theory", "⚙️", 340, "low"),
    "13": ("Computer Architecture & Microprocessor", "🔬", 265, "medium"),
    "14": ("Software Engineering", "🛠️", 50, "medium"),
    "15": ("Computer Graphics", "🎨", 320, "low"),
    "16": ("Discrete Mathematics", "∑", 180, "low"),
    "17": ("Electrical & Electronic Engineering", "⚡", 45, "low"),
}


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


SVG_IMG = re.compile(r"!\[([^\]]*)\]\(([^)\s]+\.svg)\)")


def inline_svgs(body: str, path: Path) -> str:
    """Embed local SVG figures (e.g. ![Figure: ...](assets/x.svg)) as data URIs so the site stays one file."""
    def repl(m: re.Match) -> str:
        src = (path.parent / unquote(m.group(2))).resolve()
        if not src.is_file():
            raise SystemExit(f"{path.relative_to(ROOT)} links to missing figure {m.group(2)}")
        data = base64.b64encode(src.read_bytes()).decode("ascii")
        return f"![{m.group(1)}](data:image/svg+xml;base64,{data})"
    return SVG_IMG.sub(repl, body)


def build_topic(path: Path) -> dict:
    md = path.read_text(encoding="utf-8")
    lines = md.splitlines()
    title = None
    # Use the first H1 as the title and drop it from the body (the page shows it).
    for i, line in enumerate(lines):
        if line.strip():
            if line.startswith("# "):
                title = line[2:].strip()
                lines = lines[i + 1:]
            break
    if not title:
        title = re.sub(r"^\d+\.\s*", "", path.stem).replace("-", " ").replace("_", " ").title()
    body = "\n".join(lines).strip() + "\n"
    m = re.match(r"^(\d+)\.", path.name)
    # Count words in prose only: diagram code is not reading time.
    words = len(re.findall(r"\w+", re.sub(r"```mermaid.*?```", "", body, flags=re.S)))
    body = inline_svgs(body, path)
    return {
        "id": m.group(1) if m else slug(path.stem),
        "num": m.group(1) if m else "",
        "title": title,
        "file": str(path.relative_to(ROOT)),
        "words": words,
        "md": body,
    }


def main() -> None:
    outline = json.loads(OUTLINE.read_text(encoding="utf-8"))
    subjects = []
    for folder in sorted(p for p in ROOT.iterdir() if p.is_dir() and re.match(r"^\d+\.", p.name)):
        num = folder.name.split(".")[0]
        fallback = re.sub(r"^\d+\.\s*", "", folder.name).replace("-", " ")
        name, icon, hue, priority = META.get(num, (fallback, "📘", 210, "medium"))
        files = {f.stem: f for f in folder.glob("*.md")}
        topics = []
        for part in outline.get(num, []):
            for stem in part["topics"]:
                if stem not in files:
                    raise SystemExit(f"outline.json lists '{stem}' but {folder.name}/{stem}.md does not exist")
                topic = build_topic(files.pop(stem))
                topic["part"] = part["part"]
                topics.append(topic)
        if files:
            raise SystemExit(f"Add these files to scripts/outline.json: {', '.join(folder.name + '/' + n + '.md' for n in sorted(files))}")
        if topics:
            subjects.append({"id": num, "name": name, "icon": icon, "hue": hue,
                             "priority": priority, "topics": topics})

    data = json.dumps({"subjects": subjects}, ensure_ascii=False).replace("</", "<\\/")
    marked = MARKED.read_text(encoding="utf-8").replace("</script", "<\\/script")
    html = TEMPLATE.read_text(encoding="utf-8")
    html = html.replace("/*__MARKED__*/", marked, 1).replace("/*__DATA__*/null", data, 1)

    OUT.parent.mkdir(exist_ok=True)
    tmp = OUT.with_name(f".index.{os.getpid()}.tmp")
    tmp.write_text(html, encoding="utf-8")
    tmp.replace(OUT)  # atomic: a browser never sees a half-written page
    (OUT.parent / "vendor").mkdir(exist_ok=True)
    shutil.copy(ROOT / "scripts" / "vendor" / "mermaid.min.js", OUT.parent / "vendor" / "mermaid.min.js")
    n = sum(len(s["topics"]) for s in subjects)
    print(f"Built {OUT.relative_to(ROOT)}: {len(subjects)} subjects, {n} topics, {len(html)//1024} KB")


if __name__ == "__main__":
    main()
