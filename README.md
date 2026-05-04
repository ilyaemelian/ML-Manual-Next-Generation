# Machine Learning: Manual for the Next Generation

> **The book that trains architects, not operators.**  
> **2026 Edition** — rebuilt outline (~20 numbered chapters + preface), stronger exercises, production-shaped ML. Full prose is proprietary; this repo is the **public face**: positioning, citations, and runnable code.

![Book Cover](cover.png)

---

## 2026 edition — what changed

- **Tighter audience:** serious students, early-career engineers moving into ML, and advanced learners who want **clean explanations** and **systems thinking**, not tool-chasing.
- **Quality over sprawl:** redundant narrative cut; **homework, rubrics, and worked paths** upgraded. The technical spine (thinking like an architect, 2026 stack, math you actually need, industry evaluation) is the center of gravity.
- **Split with Book 1:** economic, regulatory, and cognitive-argument chapters that used to open the ML volume now live in *Artificial Intelligence, Cognitive Inequality, and the Illusion of Progress* ([AI-Cognitive-Inequality](https://github.com/ilyaemelian/AI-Cognitive-Inequality)). Nothing was thrown away — it was **re-shelved** for the right readership.
- **Pipeline:** the manual is designed as a **credible entry** into structured practice toward ML roles; public product context (no internals): **Adaptly** — adaptive learning; [GitHub](https://github.com/ilyaemelian/adaptly) · [adaptlyapp.dev](https://adaptlyapp.dev/).

**Roadmap:** [ROADMAP.md](ROADMAP.md)

---

## The Problem

- **90-day obsolescence cycles** — models and frameworks update faster than most curricula  
- **Most ML never reaches production** — the gap between demos and shipped systems  
- **Education optimizes for tools** — not for architecture, evaluation, and failure modes  

## What this book teaches

This is not a generic “intro to ML.” It is a manual for **building ML that survives contact with reality**, with peer-reviewed backing and runnable Python.

**You will learn to:**

- Distinguish hype from engineering reality  
- Build ML systems that fail safely and recover  
- Treat feature work and evaluation as first-class disciplines  
- Navigate competition ML vs business ML  
- Understand hallucination and consistency checks — including in code  
- Think like an **architect**, not an **operator**  

---

## Outline (2026 v3 — working titles)

*Former v2 Part I (illusion / macro) and related closers are in the Cognitive Inequality volume. Below is the ML-only spine.*

| Part | Focus |
|------|--------|
| **Preface** | Bridge: who this edition is for and how to use it |
| **Part I — Thinking like an architect** | Operators vs architects · competitions vs production · features · data geometry · causation · interpretability · evaluation · systems not demos |
| **Part II — The 2026 stack** | Modern stack · RAG · agents · fine-tuning vs prompting · efficient inference · your ML machine · API dependence vs sovereignty |
| **Part III — Math and foundations** | Math you actually need · data-science layer (reworked bridge) · competitive programming and ML thinking |
| **Part IV — Into the industry** | How big tech evaluates engineers · **What you build next** (practical exit: project, repo, next step — not macro philosophy) |

Appendices (code index, resources, hardware notes, glossary) and references stay with the ML edition as **tooling**, not as duplicate of Book 1’s societal thesis.

---

## Code examples

Open-source samples in this repository (MIT — see [LICENSE-CODE](LICENSE-CODE)):

```
code/
├── ch04_hallucination_detector.py    — consistency-style checks
├── ch08_system_design_checklist.md — self-assessment: operator vs architect
└── (more samples ship as the edition stabilizes)
```

```
exercises/
└── ch07_creativity_exercise.md       — exercise stub (v2 numbering; v3 alignment in progress)
```

Python 3.11+ friendly; Colab links are refreshed on a best-effort basis (see roadmap).

---

## Author

**Ilya Emelianov** — Founder, **Adaptly** · Software (Python & C++), ML systems. Moscow School of Programming graduate with distinction. Winner of the XXXIII International Space Olympiad in Physics. First place, Yandex capstone. Production experience with NASA and Yandex-scale systems.

**Technical consultant: Nikita** — Olympiad background, Yandex ML track; production ML across competition and industry.

---

## Status

📖 **2026 rebuild in progress** — v3 outline locked for editorial; manuscript not published in this repo.  
🎯 Amazon Kindle + print — **2026** (channels TBD).  
🧭 **Roadmap:** [ROADMAP.md](ROADMAP.md)

---

## Related publications

| Title | Type | DOI | Link |
|---|---|---|---|
| *Competition ML vs. Production ML: A Systematic Gap Analysis* | Preprint | `10.5281/zenodo.18721926` | [doi.org/10.5281/zenodo.18721926](https://doi.org/10.5281/zenodo.18721926) |
| *Cognitive Inequality in the Age of Generative AI: Who Benefits and Who Falls Behind* | Preprint | `10.5281/zenodo.18746412` | [doi.org/10.5281/zenodo.18746412](https://doi.org/10.5281/zenodo.18746412) |

## Related

📕 Book 1: [AI, Cognitive Inequality, and the Illusion of Progress](https://github.com/ilyaemelian/AI-Cognitive-Inequality)  
🧭 Profile and ORCID: [github.com/ilyaemelian](https://github.com/ilyaemelian) | [0009-0006-7981-5748](https://orcid.org/0009-0006-7981-5748)

---

© 2026 Ilya Emelianov. All rights reserved.

Book text and content are proprietary. Code in `code/` is MIT — see [LICENSE-CODE](LICENSE-CODE).
