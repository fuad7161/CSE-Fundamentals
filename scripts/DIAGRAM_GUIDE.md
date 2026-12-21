# Diagram and teaching style guide

Every topic note is written the way a good teacher explains at a whiteboard: **picture first, then words**. A student should be able to revise a topic from its figures alone (the study site has a *Diagrams only* button for exactly that).

## What every topic has

1. **`> **In one line:** …`** summary (already there).
2. **A "big picture" figure straight after it**, in a section `## The big picture`. It shows the whole topic on one screen: its parts and how they connect (a concept map `flowchart`, a `mindmap`, or an SVG picture). Colour-coded, 6–14 nodes; not a wall of boxes.
3. **One figure per idea that has a shape**: anything with layers, steps, flow over time, parts of a whole, a comparison, a hierarchy, a state change, a structure in memory or a physical layout gets a figure next to the paragraph that explains it.
4. **A caption under every figure**, written as one italic paragraph that starts with `Figure:` (the site turns it into the figure's caption):

   ```markdown
   *Figure: Encapsulation. Each layer wraps the data from the layer above in its own header; only the Data Link layer also adds a trailer.*
   ```

5. **A "how to read it" callout** for any figure that is not obvious at a glance: numbered steps that walk the eye through it.
6. **At least one analogy** from everyday life, in an `> **Analogy:**` callout.

## Callouts

A blockquote whose first word is a bold label becomes a coloured box on the site (GitHub shows a normal quote):

| Write | Box | Use for |
|---|---|---|
| `> **Analogy:** …` | 💡 purple | Everyday comparison ("A router is a post office sorting desk") |
| `> **How to read this diagram:** …` | 🧭 green | Step-by-step walk through a figure |
| `> **Exam tip:** …` | 🎯 amber | Facts and numbers that are asked again and again |
| `> **Mnemonic:** …` | 🧠 pink | Memory tricks |
| `> **Common mistake:** …` | ⚠️ red | Traps, look-alike terms, wrong answers students give |
| `> **Note:** …` / `> **Key idea:** …` | 📌 accent | Everything else worth boxing |

## Choosing the diagram type

| The idea is… | Use |
|---|---|
| Parts of a topic, a classification, a family tree | `mindmap`, or `flowchart TD` with `subgraph`s |
| Steps of a process, an algorithm, a decision | `flowchart` (diamonds `{...}` for decisions) |
| Messages between two or more parties over time (protocols, handshakes, client/server) | `sequenceDiagram` (use `autonumber`, `Note over`, `rect` to group phases) |
| Things that change state (process states, TCP states, DFA, traffic light) | `stateDiagram-v2` |
| History, generations, versions | `timeline` |
| Layers, a stack, a grid, memory layout, a block of hardware | `block-beta` or an SVG |
| Header / frame / packet / instruction formats (bit fields) | `packet-beta` |
| Numbers to compare (speeds, sizes, growth of Big-O) | `xychart-beta` |
| Shares of a whole, when every slice is at least ~5% | `pie` (tiny slices are unreadable: use `block-beta` or a table instead) |
| Two-axis trade-off (cost vs speed, etc.) | `quadrantChart` |
| Tables and relationships | `erDiagram` |
| Classes, inheritance, OOP | `classDiagram` |
| Schedules, project plans, CPU scheduling timelines | `gantt` |
| Branching history | `gitGraph` |
| Anything physical or spatial that boxes draw badly: network topologies, a cable cross-section, a logic gate circuit, a waveform, a memory hierarchy pyramid, a pipeline timing grid, RAID striping across disks, a tree or linked list with pointers, a hard disk platter | **hand-drawn SVG** (below) |

Do not use a flowchart where a table is clearer, and do not draw a diagram that only repeats a bullet list.

## Colour code for Mermaid

Use colour to carry meaning, the same way in every topic. Copy only the `classDef` lines you use into the diagram, so it also renders on GitHub:

```text
classDef blue   fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#0f172a
classDef green  fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#052e16
classDef amber  fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#451a03
classDef red    fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#450a0a
classDef purple fill:#ede9fe,stroke:#7c3aed,stroke-width:2px,color:#2e1065
classDef teal   fill:#ccfbf1,stroke:#0d9488,stroke-width:2px,color:#042f2e
classDef gray   fill:#f1f5f9,stroke:#64748b,stroke-width:1.5px,color:#0f172a
classDef key    fill:#fde68a,stroke:#b45309,stroke-width:3px,color:#451a03
```

| Colour | Meaning |
|---|---|
| blue | the main subject, input, user / client side, hardware |
| purple | software, abstract or logical things, the "brain" (CPU, OS, control) |
| teal | storage, memory, network, data in transit |
| green | output, success, the correct / recommended choice, "yes" path |
| amber | processing, a decision, a warning, a middle step |
| red | errors, attacks, failure, the wrong choice, "no" path |
| gray | external / background things, context |
| key | the one thing to remember in this figure (use once) |

Apply with `A:::blue` or `class A,B blue`. Keep 2–4 colours per diagram. Leave the theme's own defaults for sequence, state and timeline diagrams (the site themes them).

### Mermaid rules (to keep every diagram parsing)

- Quote any label that contains punctuation, brackets, `/`, `:` or `#`: `A["IP: 192.168.1.1/24"]`.
- Line breaks inside labels: `<br/>`. Bold: `<b>…</b>`. No Markdown inside labels.
- No `%%{init}%%` blocks, no `click`, no `style` on edges, no emoji-only node ids.
- No `;` or `#` inside sequence-diagram messages or notes (`;` ends a statement): use a comma.
- Node ids are plain words (`CPU`, `L1`), not reserved words (`end`, `graph`, `subgraph`, `class`, `style`); write `End` / `Finish` instead of `end`.
- Keep it readable on a laptop: at most ~14 nodes, labels ≤ 6 words per line; split big ideas into two figures.
- `flowchart LR` for a pipeline of steps, `TD` for hierarchies. Aim for a shape that fits a laptop screen: wider than tall is best, never more than ~3× as wide as tall (it shrinks to unreadable) nor a chain of more than ~5 decisions (it gets very tall).
- A subgraph's own `direction` is ignored when an edge links a node inside it to a node outside: link to the subgraph id instead (`A --> SUBGRAPHID`).

## Hand-drawn SVG figures

Put them in an `assets/` folder inside the subject folder and link with a normal image, alt text starting with `Figure:`:

```markdown
![Figure: Star topology](assets/topology-star.svg)

*Figure: Star topology. Every device has its own cable to the central switch, so one broken cable takes down only one device.*
```

Rules:

- File name: `<topic-number>-<short-name>.svg`, e.g. `04-topology-star.svg`, lowercase, hyphens.
- Root: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 W H" width="W" height="H" font-family="system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif">`; W between 560 and 900.
- First child: a light "paper" background `<rect width="100%" height="100%" rx="14" fill="#ffffff"/>`. The figure is shown as-is in dark mode, so all text is dark (`#0f172a` / `#334155`) on this light background.
- Same palette as above (fills `#dbeafe #ede9fe #ccfbf1 #dcfce7 #fef3c7 #fee2e2 #f1f5f9`, strokes `#2563eb #7c3aed #0d9488 #16a34a #d97706 #dc2626 #64748b`).
- Text at least 13 px, titles 16–18 px bold. Label everything; add small numbered circles (①②③) when the text walks through steps.
- Arrows: define one `<marker>` in `<defs>` and use `marker-end`.
- Hand-written, static, well-formed XML: no scripts, no external fonts or images, no `foreignObject`.
- Must be correct: positions, counts and labels match the text (8 bits in a byte, 7 OSI layers, and so on).

**Every caption and "how to read" callout must match its figure exactly**: step numbers (`autonumber` counts every message, including self-messages), node names, counts and colours.

## Checking

Every Mermaid block must parse, and every SVG must be well-formed with a `viewBox`:

```bash
npm install --prefix scripts --no-save mermaid@11.17.2 jsdom   # once
node scripts/check_diagrams.mjs [0-9]*/*.md
```

Then rebuild the site and look at the page:

```bash
python3 scripts/build_site.py
```
