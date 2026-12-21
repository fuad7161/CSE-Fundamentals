# This is for CSE Fundamental topic coverage

## Study site

Open `site/index.html` in any browser to read every topic as a clean web page, with search, progress tracking and dark mode.

Every topic is taught picture-first: a colour-coded *big picture* figure at the top, a numbered figure for each idea with a caption, and coloured callouts (analogy, how to read the diagram, exam tip, common mistake). Click any figure to open it full screen with zoom, or switch a topic to **Diagrams only** for quick revision.

When writing or editing a note, follow [`scripts/DIAGRAM_GUIDE.md`](scripts/DIAGRAM_GUIDE.md): which diagram type to use, the colour code, and how to add hand-drawn SVG figures (kept in each subject's `assets/` folder).

After editing or adding notes, rebuild it:

```bash
python3 scripts/build_site.py
```

The order of topics in each subject, and the parts they are grouped into, come from `scripts/outline.json`. When you add a new note, add its file name there too (the build tells you if one is missing).
