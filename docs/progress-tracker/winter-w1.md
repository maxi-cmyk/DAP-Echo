# Winter Week 1 Progress

**Period:** 2026-12-08 – 2026-12-15  
**Target Deliverables:** Repo + hello-world on test device (Max), preliminary CV model shortlist (Max), toy bandit notebook (Coen).  
**Team Availability:** Shan He, Rae overseas.

---

## Platform (Max)
- **Status:** Done
- **Done:**
  - Initialized `DAP-Echo` repo structure (`app/`, `ml/cv/`, `ml/recommender/`, `docs/`) with privacy-first [.gitignore](../../.gitignore) and cross-platform [.gitattributes](../../.gitattributes) for Windows teammates.
  - Built Echo Flutter hello-world app ([app/lib/main.dart](../../app/lib/main.dart)) and verified on both a physical **Samsung Galaxy S22 Ultra** and **Android Emulator** (`flutter analyze`: 0 issues; `flutter test`: passing).
  - Removed unused `app/ios/` boilerplate until Week 3 platform sign-off (regeneratable via `flutter create --platforms ios .`).
  - Confirmed no Docker needed (on-device Flutter + Colab).
- **Artifacts / Decisions:**
  - [001 — Platform & Playtest Distribution](../decisions/001-platform-and-distribution.md) (for Week 3 review with Shan He)

---

## CV (Max)
- **Status:** Done (local test-set labelling setup done; photo collection/labelling continues into Week 2)
- **Done:**
  - Benchmarked 4 candidate encoders on Colab CPU & T4 GPU ([01_encoder_benchmark.ipynb](../../ml/cv/01_encoder_benchmark.ipynb)).
  - Built dataset download pipeline ([02_data_pipelines.ipynb](../../ml/cv/02_data_pipelines.ipynb)) into shared Google Drive (`MyDrive/DAP-Echo/data/`):
    - **Open Images V7:** `1,500` validation images across `24` classes (`open_images/manifest_w1.csv`).
    - **Places365 (256×256 val):** `5,300` filtered images across `53` scenes (`places365/places365_reminiscence_val.tar` + `manifest_reminiscence_val.csv`).
  - Created local test-set labelling schema, Sheets template, and validator ([ml/cv/labelling/](../../ml/cv/labelling/)).
  - Audited existing pre-programme EDA ([ml/Team30_EDA.ipynb](../../ml/Team30_EDA.ipynb)) and wrote lean Week 2 execution plan ([ml/cv/nextSteps.md](../../ml/cv/nextSteps.md)).
- **Key Metrics:**
  - **MobileCLIP-S1 (Primary):** `21.54M` params, `~20.5 MB` INT8, `512`-dim, zero-shot capable (`356.6 ms` unfused CPU / `30.6 ms` T4).
  - **CLIP-ViT-B/32 (Baseline ref):** `87.85M` params, `~83.8 MB` INT8, `512`-dim.
  - **SigLIP-B/16 (Accuracy ceiling):** `92.88M` params, `~88.6 MB` INT8, `768`-dim.
  - **MobileNetV3-Large (Fallback):** `4.20M` params, `~4.0 MB` INT8, `21.8 ms` CPU (vision-only, no zero-shot).
- **Artifacts / Decisions:**
  - [002 — CV Encoder Shortlist](../decisions/002-cv-encoder-shortlist.md)
  - [ml/cv/week1_encoder_benchmark_results.csv](../../ml/cv/week1_encoder_benchmark_results.csv)

---

## Recommender (Coen)
- **Status:** Done
- **Done:**
  - Built toy contextual-bandit notebook ([01_toy_bandits.ipynb](../../ml/recommender/01_toy_bandits.ipynb)): LinUCB, Linear Thompson Sampling, random and popularity baselines on a synthetic environment (`300` items, `20` candidates/round, `500` rounds, `30` simulated users).
  - Swept exploration strength (`α`, `v`), feature size (`d = 16 / 65 / 97`) and reaction noise; added a sessions-to-adapt metric (`20` photos/session).
- **Key Metrics (`d = 16`):**
  - **Regret@500:** LinUCB `46`, LinTS `51`, popularity `115`, random `199`. **Positive-response rate:** `~0.80` (both bandits) vs `0.66` (popularity) / `0.50` (random).
  - **Preference recovery** cos(θ̂, θ*): `0.79` (LinUCB), `0.78` (LinTS). Both bandits beat popularity from **session 2**.
- **Key Findings:**
  - At real feature sizes (`d = 65 / 97`) neither bandit beats popularity within `500` rounds (regret `~67–75` vs `~55–58`). This is partly a toy artefact (random vectors weaken the personal signal as `d` grows); to recheck on real features in Week 2, with a fixed photo library and a caretaker-profile warm start.
  - LinTS is far more sensitive to its exploration parameter than LinUCB (regret `48 → 98` as `v` goes `0 → 2`, vs `45–48` across all `α`); bandit choice deferred to Week 4.
  - Pure greedy did about as well as tuned exploration, because fresh random candidates explore for free. This is unlikely to hold with a person's small, fixed library.

---

## UI/UX (Shan He)
- **Status:** Scheduled for Winter Week 3 (overseas during Week 1)

---

## Open Questions & Blockers
- [ ] **Team:** Confirm everyone has access to `MyDrive/DAP-Echo/` (click *Add shortcut to Drive* → `MyDrive/DAP-Echo` so Colab paths match).
- [ ] **Max (Week 2, before Dec 19):** Collect & label 200+ local Singapore/family test photos, run zero-shot baseline (`03`), and train linear scene/object heads + 32D/64D PCA (`04`).
- [x] **Coen:** Push Week 1 toy bandit notebook into `ml/recommender/`.
- [ ] **Coen (Week 3):** Confirm PCA feature format (`32D` vs `64D`) on real features in the simulator (see [003 — CV-to-Bandit Feature Handoff](../decisions/003-cv-to-bandit-handoff.md)).
- [ ] **Shan He (Week 3):** Review [001 — Platform & Playtest Distribution](../decisions/001-platform-and-distribution.md) to lock Android-only vs. iOS and playtest distribution method.
