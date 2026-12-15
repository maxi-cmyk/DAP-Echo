# Echo — Progress Tracker

**Last updated:** 2026-12-15  
**Source plan:** [docs/references/04-milestones-and-plan.md](references/04-milestones-and-plan.md)

---

## Summary by Phase

| Period | Track | Owner | Status | Deliverables / Evidence |
| :--- | :--- | :--- | :---: | :--- |
| **Proposal / Pre-programme** | Scope, initial EDA, zero-shot CLIP feasibility check | Team | **Done** | Proposal approved (`LGTM!` in mentor check-in); reference split into [docs/references/](references/) |
| **Winter Week 1** | **Platform:** Flutter project, repo setup, hello-world on Android phone & emulator, playtest/distribution options | Max | **Done** | [app/lib/main.dart](../app/lib/main.dart) verified on Galaxy S22 Ultra + Android emulator; `flutter analyze` & `flutter test` passing; Windows-ready [.gitattributes](../.gitattributes) + [README.md](../README.md); [docs/playtest-and-distribution.md](playtest-and-distribution.md) |
| **Winter Week 1** | **CV:** Preliminary encoder benchmark (MobileCLIP, SigLIP, MobileNet), data pipelines, dataset subset downloads | Max | **Done** | [ml/cv/01_encoder_benchmark.ipynb](../ml/cv/01_encoder_benchmark.ipynb), [ml/cv/02_data_pipelines.ipynb](../ml/cv/02_data_pipelines.ipynb), [docs/cv-model-shortlist.md](cv-model-shortlist.md), [ml/cv/week1_encoder_benchmark_results.csv](../ml/cv/week1_encoder_benchmark_results.csv); Open Images V7 (`1,500` imgs) + Places365 (`5,300` imgs) in Google Drive (`MyDrive/DAP-Echo/data/`) |
| **Winter Week 1** | **CV:** Local test-set labelling setup (200–300 SG/family photos) | Max | **In progress** | Schema, template & validator done ([ml/cv/labelling/](../ml/cv/labelling/)); image collection & labelling pending for Week 2 |
| **Winter Week 1** | **Recommender:** Rough candidate bandits (linear Thompson sampling, LinUCB) + random/popularity baselines on toy env | Coen | **Pending / External** | Tracked in `ml/recommender/` (not yet merged to `main`) |
| **Winter Week 2** | **CV (Milestone 1):** Finish 200–300 labelled local test set, zero-shot tagger baseline, CV model v1 (scene & object heads), 32D/64D PCA | Max | **Not started** | Detailed execution plan in [ml/cv/nextSteps.md](../ml/cv/nextSteps.md) (target: before Dec 19) |
| **Winter Week 2** | **Recommender (Milestone 1):** Simulator v1 + random/popularity baselines | Coen | **Not started** | — |

---

## Key Decisions Locked So Far

1. **App platform:** Android-first Flutter app (`app/ios/` removed until Week 3 confirmation; regeneratable via `flutter create --platforms ios .`). No Docker needed.
2. **Primary CV encoder:** **MobileCLIP-S1** (21.5M params, ~20.5 MB INT8, 512-dim, zero-shot capable), benchmarked against **CLIP-ViT-B/32** (baseline) and **SigLIP-B/16** (accuracy ceiling), with **MobileNetV3-Large** (4.2M params, 21.8 ms CPU) as ultra-light fallback.
3. **Data storage:** Large datasets, personal/local test-set photos, cached embeddings, and checkpoints stay in shared Google Drive (`MyDrive/DAP-Echo/`) and are gitignored in [.gitignore](../.gitignore).

---

## Open Blockers / Immediate Next Actions

- [ ] **Max (before Dec 19):** Collect & label 200+ local Singapore/family test photos, run zero-shot baseline (`03_zeroshot_baseline.ipynb`), and train linear scene/object heads + PCA (`04_train_heads_v1.ipynb`) — see [ml/cv/nextSteps.md](../ml/cv/nextSteps.md).
- [ ] **Team:** Confirm everyone has access to `MyDrive/DAP-Echo/` (via *Add shortcut to Drive*).
- [ ] **Coen:** Commit Week 1 toy bandit notebook into `ml/recommender/`.
- [ ] **Shan He (Week 3):** Review [docs/playtest-and-distribution.md](playtest-and-distribution.md) to lock Android-only vs. iOS and playtest distribution method.
