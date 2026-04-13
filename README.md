# eval() · by Ray

> Bi-weekly evals for enterprise GenAI — research-backed, code-first, gamified.

**Newsletter:** [evalbyray.substack.com](https://evalbyray.substack.com)  
**Author:** Ray | [LinkedIn](https://linkedin.com/in/YOUR_HANDLE)

---

## What This Repo Is

Every issue of `eval()` ships a working code artifact. This repo is that code — 
one directory per issue, growing across 4 seasons from simple eval scripts 
to full enterprise eval platforms.

Follow along, attempt the challenges, level up.

---

## Season Map

| Season | Theme | Issues | Level |
|--------|-------|--------|-------|
| 1 | Foundations | 1–8 | Vibe Checker → Eval Engineer |
| 2 | RAG Evals | 9–16 | Eval Engineer → Eval Practitioner |
| 3 | Agentic Evals | 17–24 | Eval Practitioner → Eval Architect |
| 4 | Enterprise-Scale Evals | 25–32 | Eval Architect → Eval Expert |

---

## Community Leaderboard

Completed a challenge? [Submit via GitHub Issue](../../issues/new?template=challenge-submission.md) 
and get added to the leaderboard.

→ [View Leaderboard](leaderboard/README.md)

---

## How to Use This Repo

Each issue folder contains:
- `README.md` — context, challenge prompt, and all three tiers
- `eval_*.py` — Ray's build artifact for the issue
- `tests/` — test suite for the build

Clone, run the tests, attempt the challenge, share your solution.

```bash
git clone https://github.com/YOUR_HANDLE/eval-by-ray
cd eval-by-ray/season-1-foundations/issue-01-why-evals-matter
pip install pytest
pytest tests/ -v
```
