# Milestones & Project Plan

> Source: [Team 30 DAP Project Proposal](https://docs.google.com/document/d/1pa0SmWUyksGX9nxXc63Oqnyg0jnxz2oABCV1V4ZMKj0/edit)

**9. Project Milestones**

**Note:** *Define 4 major milestones that take the project from initial validation to final completion. Each milestone should have clear tasks and a success criterion / deliverable so that the team and mentors can tell when it is complete.*

| **Milestone** | **Main Goals / Tasks** | **Success Criteria / Key Deliverable** | **Target Completion** |
| :---: | :---: | :---: | :---: |
| Milestone 1 | Data and baselines: download dataset subsets; label a 200–300 photo test set; zero-shot CLIP tagger; random and popularity recommender baselines; build the synthetic user simulator. | Baseline metrics recorded for both the tagger and the recommender; simulator generating Echo-format logs. | End of Winter Week 2 |
| Milestone 2 | Core models: fine-tuned tagger with scene, object and era outputs; content-based + Thompson-sampling recommender; offline evaluation on KuaiRec and the simulator. | Tagger beats zero-shot precision@5; recommender beats baselines on positive-response rate. | Sem 2 Week 5 |
| Milestone 3 | Integrated prototype: export models to ONNX/TFLite; wire them into Echo; store interaction logs locally; caretaker report v1. | End-to-end demo with no cloud inference; latency benchmark on target hardware. | Sem 2 Week 7 (mid-term) |
| Milestone 4 | Validation and showcase: usability sessions with caretakers or older adults; refine reward and reports; optional Flutter tablet port. | Feedback from at least 5 testers; final evaluation report and live demo. | Final showcase |

**Suggested progression (adapt as needed):** data collection / preprocessing → feature engineering / model development → validation / prototype → final refinement, deployment, and showcase.

---

**11. Project Plan**

**Note:** *Plan realistically and front-load important work where possible. Aim to have Milestone 2 completed by around Week 5 of Term 2. Earlier weeks should be more concrete; later weeks may remain broader if details are not yet known.*

| **Week / Period** | **Main Goals / Planned Work** | **Milestone / Deliverable** | **Team Notes (availability, exams, etc.)** | **DAP / Mentor Notes** |
| :---: | :---: | :---: | :---: | :---: |
| Proposal / Pre-programme | Lock scope; refactor repo and remove cloud dependencies from the plan; zero-shot CLIP feasibility test on \~50 photos; download dataset subsets; initial EDA done. | Proposal submitted, initial EDA | Done |  |
| Winter - Week 1 | Platform (Max): Flutter project and repo; get a hello-world build onto an Android phone and an emulator; list playtest and distribution options for Week 3 confirmation. CV (Max): preliminary benchmark of MobileCLIP, small SigLIP and MobileNet; set up data pipelines; download dataset subsets from EDA; start labelling the local test set. Put into a drive and share with the team. Recommender (Coen): rough versions of the candidate bandits (linear Thompson sampling, LinUCB) plus random and popularity baselines on a toy environment, to see how they behave. | Repo and hello-world on a test device (Max) preliminary model shortlist (Max) bandit approximation notebook (Coen) | Shan He, Rae overseas |  |
| Winter - Week 2 | Finish labelled test set; zero-shot tagger baseline (Max), CV model v1. Simulator v1 and random/popularity baselines (Coen); start training scene and object heads. | Milestone 1 (Max, Coen) | Shan He, Rae overseas |  |
| Winter - Week 3 | UI/UX (Shan He): draft the UI/UX flow (feed, caretaker mode, profile, reports), to be reviewed by the team after. Platform (Shan He): confirm emulator vs phone, Android only vs iOS too, and how we playtest. Bandits (Coen, Shan He): first test of the bandit systems in the simulator against the baselines. | UI/UX flow v1 (Shan He); platform and playtest decision first bandit test results (Coen) | Max, Rae overseas |  |
| Winter - Week 4 | Recommender (Coen): pick the bandit; reward design from implicit feedback. UI/UX and data (Shan He, Coen): refine the flow; design local SQLite schema on device. CV (Max, Rae, as they return): fine-tune the CV model; error analysis on Singapore photos. | Bandit selected (Coen) UI/UX flow v2 and SQLite schema (Shan He) fine-tuned tagger v1 (Max, Rae) | Max (back 28 dec), Rae overseas (back 26 dec) |  |
| Sem 2 - Week 1 | Era-estimation head; KuaiRec offline replay evaluation. | Evaluation notebook v1 | Term starts |  |
| Sem 2 - Week 2 | Tune reward and bandit hyperparameters; simulator v2. | Recommender results |  |  |
| Sem 2 - Week 3 | Tagger error analysis on local photos; iterate. | Tagger results |  |  |
| Sem 2 - Week 4 | Finalise both models; compare against baselines. | Evaluation report draft |  |  |
| Sem 2 - Week 5 | Write up results; buffer week. | Milestone 2 |  |  |
| Sem 2 - Weeks 6 | Export models to ONNX/TFLite; latency benchmark; integrate into Echo. | Local inference working |  |  |
| Sem 2 - Weeks 7 | Local interaction logging; caretaker report v1; prepare mid-term demo. | Milestone 3 |  |  |
| Hack Day | Mid-Term presentation | Integrated demo |  |  |
| Sem 2 - Weeks 8 | Recruit testers (caretakers, older adults); usability session plan. | Test plan |  |  |
| Sem 2 - Weeks 9 | Run usability sessions; collect feedback. | Feedback summary |  |  |
| Sem 2 - Weeks 10 | Refine reward, UI and reports based on feedback; optional Flutter port. | Refined prototype |  |  |
| Sem 2 - Weeks 11 | Final evaluation report; showcase preparation. | Milestone 4 | Finals prep |  |
| Final Showcase / Wrap-up | Final presentation | Demo + final report |  |  |

---

## Mentor Check-In Plan (Winter)

**Project Plan (winter)**

**Note:** *Plan realistically and front-load important work where possible. Aim to have Milestone 2 completed by around Week 5 of Term 2. Earlier weeks should be more concrete; later weeks may remain broader if details are not yet known.*

| **Week / Period** | **Main Goals / Planned Work** | **Milestone / Deliverable** | **Team Notes (availability, exams, etc.)** | **DAP / Mentor Notes** |
| :---: | :---: | :---: | :---: | :---: |
| Proposal / Pre-programme | Lock scope; refactor repo and remove cloud dependencies from the plan; zero-shot CLIP feasibility test on \~50 photos; download dataset subsets; initial EDA done. | Proposal submitted, initial EDA | Done | LGTM! |
| Winter - Week 1 | Platform (Max): Flutter project and repo; get a hello-world build onto an Android phone and an emulator; list playtest and distribution options for Week 3 confirmation. CV (Max): preliminary benchmark of MobileCLIP, small SigLIP and MobileNet; set up data pipelines; download dataset subsets from EDA; start labelling the local test set. Put into a drive and share with the team.  Recommender (Coen): rough versions of the candidate bandits (linear Thompson sampling, LinUCB) plus random and popularity baselines on a toy environment, to see how they behave. | Repo and hello-world on a test device (Max) preliminary model shortlist (Max) bandit approximation notebook (Coen) | Shan He, Rae overseas |  |
| Winter - Week 2 | Finish labelled test set; zero-shot tagger baseline (Max), CV model v1. Simulator v1 and random/popularity baselines (Coen); start training scene and object heads. | Milestone 1 (Max, Coen) | Shan He (back 16 dec), Rae overseas |  |
| Winter - Week 3 | UI/UX (Shan He): draft the UI/UX flow (feed, caretaker mode, profile, reports), to be reviewed by the team after. Platform (Shan He): confirm emulator vs phone, Android only vs iOS too, and how we playtest. Bandits (Coen, Shan He): first test of the bandit systems in the simulator against the baselines. | UI/UX flow v1 (Shan He); platform and playtest decision first bandit test results (Coen) | Max, Rae overseas |  |
| Winter - Week 4 | Recommender (Coen): pick the bandit; reward design from implicit feedback. UI/UX and data (Shan He, Coen): refine the flow; design local SQLite schema on device. CV (Max, Rae, as they return): fine-tune the CV model; error analysis on Singapore photos. | Bandit selected (Coen) UI/UX flow v2 and SQLite schema (Shan He) fine-tuned tagger v1 (Max, Rae) | Max overseas (back 28 dec), Rae overseas (back 26 dec) |  |
