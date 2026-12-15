# Echo — Progress Tracker

One markdown file per week (`winter-w1.md`, `winter-w2.md`, `sem2-w1.md`, ...) with fixed per-track sections so teammates can update their own track on separate branches without merge conflicts.

Major architectural decisions live in [docs/decisions/](../decisions/) (one numbered file per decision). Reference proposal sections live in [docs/references/](../references/).

## Weekly Logs
- [Winter Week 1](winter-w1.md) — Repo/Flutter hello-world, CV encoder benchmark & data pipelines, labelling kit *(Platform & CV done; Recommender pending merge)*
- Winter Week 2 — *upcoming (Milestone 1)* — see [ml/cv/nextSteps.md](../../ml/cv/nextSteps.md)

## Architectural Decisions
- [001 — Platform & Playtest Distribution](../decisions/001-platform-and-distribution.md) *(Draft — Week 3 sign-off)*
- [002 — CV Encoder Shortlist](../decisions/002-cv-encoder-shortlist.md) *(MobileCLIP-S1 primary)*

---

## Weekly Log Template

Copy into a new file (e.g., `winter-w2.md`) and edit only your track's section:

```markdown
# Winter Week N Progress

**Period:** YYYY-MM-DD – YYYY-MM-DD  
**Milestone / Target:** <from docs/references/04-milestones-and-plan.md>

## Platform
- **Done:**
- **Artifacts / Links:**

## CV
- **Done:**
- **Metrics / Findings:**
- **Artifacts / Links:**

## Recommender
- **Done:**
- **Metrics / Findings:**
- **Artifacts / Links:**

## UI/UX
- **Done:**
- **Artifacts / Links:**

## Open Questions & Blockers
- [ ] <owner>: <question or blocker>
```
