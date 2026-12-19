# Winter Week 4 Progress (CV Model v2)

**Period:** 2026-12-19 – 2026-12-28 
**Milestone / Target:** Towards **Milestone 2** — Fix Western-to-SG scene domain shift, slash safety filter FPR, beat zero-shot object mAP while keeping `R-Precision@5 >= 0.85`, and preserve the ADR 003 bandit handoff contract.  
**Locked Decisions:** [002 — CV Encoder Shortlist & Selection](../decisions/002-cv-encoder-shortlist.md) (`MobileCLIP-S1`), [003 — CV-to-Bandit Feature Handoff](../decisions/003-cv-to-bandit-handoff.md) (`features_64d`, `d = 97`).

---

## Platform
- **Done:** *(Resumes Sem 2 / per Shan He Week 3 confirmation)*
- **Artifacts / Links:** [001 — Platform & Playtest Distribution](../decisions/001-platform-and-distribution.md)

---

## CV (Max & Rae — CV Model v2 Fine-Tuning & Calibration)

- **Status:** **CV Model v2 complete & verified end-to-end** ([ml/cv/05_cv_model_v2.ipynb](../../ml/cv/05_cv_model_v2.ipynb) executed with 0 cell errors against frozen `local_test_set`, `N = 266`). Week 1–2 notebooks archived under [ml/cv/archive/](../../ml/cv/archive/README.md).
- **Done:**
  - [x] Reproduced CV Model v1 Gate 2 & Gate 3 baseline from Drive cache (`0.0000` diff across all 9 checks vs [winter-w2.md](winter-w2.md)).
  - [x] Ran Ponytail-vetted Step 1 zero-training pass on cached `MobileCLIP-S1` embeddings (multi-prompt SG scenes, contrastive vintage-safe anchors, concrete visual tag prompts, `oi_va`-tuned object LR+ZS blend).
  - [x] Upgraded [ml/cv/fetch_sg_images.py](../../ml/cv/fetch_sg_images.py) with `gcmcontinue` pagination, `--exclude-csv`, and `--split train` (52 curated scene + safety categories; self-check passed against all `279` test titles/URLs).
  - [x] Assembled strictly disjoint `sg_train_split` + clean real-photo safety top-up (`459` fetched → `35` non-photo/off-topic filtered by title regex → `2` East Coast Park near-duplicates dropped at `cos >= 0.96` → **`422` clean training images**, **`max_cos_to_test = 0.8932`**, `0` title/URL/filename overlap).
  - [x] Trained & evaluated CV Model v2 frozen-embedding `LogisticRegression` heads with strict validation/OOF selection (zero `local_test_set` peeking).
  - [x] Exported pure-NumPy `cv_v2_heads.npz`, updated `bandit_features_schema.json`, and verified drop-in ADR 003 `local_test_bandit_features.npz` (`features_32d: (266, 65)`, `features_64d: (266, 97)`) in local Drive mirror.
  - [x] Archived Week 1–2 notebooks (`01`–`04`) to [ml/cv/archive/](../../ml/cv/archive/README.md).
  - [x] Uploaded the 6 disjoint training input files (`~1.1 MB` total) to `MyDrive/DAP-Echo/` (`data/sg_train_split/`, `data/sg_safety_topup/`, `embeddings_cache/mobileclip_s1_sg_*.npz`) and hardened + re-verified [05_cv_model_v2.ipynb](../../ml/cv/05_cv_model_v2.ipynb) in a JPEG-free Colab mirror (`2.7s`, `0` errors, all `7` outputs verified).
  - [x] Completed v2 confusion-matrix & per-class error diagnosis (`void_deck_hdb` `4/16`, `event_hall_restaurant` `7/15 → hawker_kopitiam`, `5/8` safety FNs are hospital exteriors, `24` safety FPs cluster on 1950s B&W + mosque ablution/void decks) and documented the CV Model v3 plan + verified dataset sources in [ml/cv/nextSteps.md](../../ml/cv/nextSteps.md).

### 1. Gate 2 — Validation / OOF Selection (Zero Test Leakage)

| Task | Validation Split | N | Selected Hyperparameters | Score |
| :--- | :--- | :---: | :--- | :---: |
| **SG Scene Macro-F1** | 4-fold stratified OOF (`sg_train_clean`) | `422` | `class_weight="balanced"`, `C=3.0`, `alpha=1.00` | **`0.7399`** |
| **Open Images Object Macro mAP** (`7` active classes) | `oi_va` (20% holdout, `seed=42`) | `303` | `C=1.0`, `alpha=0.90` (LR `0.8883` → blend `0.9136`) | **`0.9136`** *(vs `0.8494` v1)* |
| **Safety ROC-AUC** | 5-fold stratified OOF (`sg_train_clean` + `3,437` Places365/OI safe negatives) | `422` | `class_weight="balanced"`, `C=3.0`, `beta=0.70`, `thr@95=0.203`, `thr@98=-0.168` | **`0.9782`** |

### 2. Gate 3 — Held-Out Local Test Set (`local_test_set`, `N = 266`)

| Model | Scene `cov10` Top-1 | Scene `all13` Top-1 | Scene `all13` Top-3 | SG-Only (`void_deck`, `kampong`) | Obj mAP (`9` mapped) | Obj `R-P@3` | Life mAP | Raw `P@5` | **`R-P@5`** | `Recall@5` | Sens Recall | Sens FPR |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| CLIP-ViT-B/32 (ZS Baseline) | `0.6134` | `0.5150` | `0.7857` | `0.6786` | `0.6059` | `0.7749` | `0.4455` | `0.2827` | `0.7159` | `0.7140` | `0.9767` | `0.5381` |
| MobileCLIP-S1 (Zero-Shot v1) | `0.6031` | `0.5113` | `0.8271` | `0.7143` | `0.6879` | `0.7879` | `0.5112` | `0.3023` | `0.7786` | `0.7769` | `0.9070` | `0.4888` |
| SigLIP-B/16 (ZS Ceiling) | `0.5773` | `0.5113` | `0.8045` | `0.6429` | `0.6080` | `0.8258` | **`0.5491`** | `0.2669` | `0.6310` | `0.6289` | `0.8837` | `0.2825` |
| CV Model v1 (MobileCLIP-S1 + Linear) | `0.4845` | `0.3684` | `0.6692` | `0.7143` | `0.5985` | `0.9426` | `0.5112` | `0.3398` | `0.8502` | `0.8482` | `0.9070` | `0.4888` |
| **CV v2 Zero-Training (Multi-Prompt ZS)** | `0.7010` | `0.5977` | `0.8271` | **`0.8929`** | `0.6639` | `0.9264` | `0.5015` | `0.3233` | `0.8265` | `0.8245` | `0.8372` | `0.3767` |
| **CV Model v2 (`SG LR`, `thr@95`)** | **`0.7113`** | **`0.6466`** | **`0.8496`** | `0.3214`\* | **`0.7009`** | **`0.9556`** | `0.5015` | **`0.3504`** | **`0.8904`** | **`0.8882`** | `0.8140` | **`0.1076`** |
| **CV Model v2 (`SG LR`, `thr@98`)** | **`0.7113`** | **`0.6466`** | **`0.8496`** | `0.3214`\* | **`0.7009`** | **`0.9556`** | `0.5015` | **`0.3504`** | **`0.8904`** | **`0.8882`** | `0.8837` | `0.3184` |

*\*Honest note on `alpha=1.00` & near-target items:*
- **Scene `all13` (`0.6466` vs `0.70` target) & `sg_only` (`0.3214` vs `0.80` target):** 4-fold OOF macro-F1 on `sg_train_clean` selected pure SG LR (`alpha=1.00`) over blending with zero-shot. Because `void_deck_hdb` only has **`4`** clean training images (and `kampong` mixes Malaysian villages), pure LR underperforms multi-prompt zero-shot on those two classes (`0.250` / `0.417` vs `0.875` / `0.917` in zero-training v2!). With a fixed residual blend (`alpha=0.50`, verified separately in scratch — NOT cherry-picked on test), scenes reach `cov10=0.7784`, `all13=0.6955`, `sg_only=0.6429`. Fix properly in Sem 2 by adding `20+` verified `void_deck_hdb` and SG `kampong` photos to `sg_train_split`.
- **Safety (`thr@95`: `Recall=0.8140, FPR=0.1076`; `thr@98`: `Recall=0.8837, FPR=0.3184`):** Ranking separability jumped massively (**ROC-AUC `0.8619 → 0.9148`, PR-AUC `0.6283 → 0.8256`**), cutting FPR **4.5×** at `thr@95`. The remaining recall gap vs `>= 0.90` at `FPR <= 0.15` comes almost entirely from **`hospital_illness`** (`6/11` at `thr@95`, `8/11` at `thr@98`) because Wikimedia training positives are mostly indoor beds/operating rooms while `local_test_set` includes exterior Singapore hospital buildings.

### 3. Safety Ablation & Per-Flag Recall (`N = 266`, `43` sensitive positives)

| Scorer | ROC-AUC | PR-AUC | Recall | FPR |
| :--- | :---: | :---: | :---: | :---: |
| V2 Contrastive ZS (`margin=0`) | `0.8725` | `0.7590` | `0.8372` | `0.3767` |
| CV v2 Safety Head (`OOF thr@95`) | **`0.9148`** | **`0.8256`** | `0.8140` | **`0.1076`** |
| CV v2 Safety Head (`OOF thr@98`) | **`0.9148`** | **`0.8256`** | `0.8837` | `0.3184` |

Per-flag caught (`thr@95` / `thr@98`): `war_occupation`: **`19/20 (0.950)` / `20/20 (1.000)`** · `funeral_grief`: `10/12 (0.833)` / `10/12 (0.833)` · `hospital_illness`: `6/11 (0.545)` / `8/11 (0.727)`.

### 4. Per-Scene Top-1 Breakdown (CV Model v2)

| Scene | Top-1 | `n` | Scene | Top-1 | `n` |
| :--- | :---: | :---: | :--- | :---: | :---: |
| `home_living_room` | **`1.000`** | 13 | `beach_park_nature` | `0.765` | 17 |
| `hawker_kopitiam` | `0.739` | 23 | `wet_market` | `0.733` | 15 |
| `temple_place_of_worship` | `0.727` | 33 | `kitchen_dining` | `0.692` | 13 |
| `workplace_office` | `0.692` | 13 | `street_shophouse` | `0.667` | 39 |
| `other` | `0.659` | 44 | `school_classroom` | `0.615` | 13 |
| `kampong` | `0.417` | 12 | `event_hall_restaurant` | `0.267` | 15 |
| `void_deck_hdb` | `0.250` | 16 | | | |

### 5. Gate 4 — PCA & ADR 003 Handoff Check
- Frozen `pca_32.npz` (`ρ = 0.8030`) and `pca_64.npz` (`ρ = 0.8468`) unchanged on `local_test_set`.
- `local_test_bandit_features.npz` (`features_32d: (266, 65)`, `features_64d: (266, 97)`, `float32`, finite, `scene_probs_10` sums to `1.0`) passes Coen's exact ADR 003 loader snippet with zero code changes required.
- Pure-NumPy model weights exported to `cv_v2_heads.npz` (zero PyTorch dependency at inference time, ready for Dart/ONNX export in Sem 2 W6).

### 6. Error Analysis (`v2_worst20_errors.csv`)
- Images with **`0.0` `R-P@5` dropped from `17/20` (v1) to `10/20` (v2)**; the remaining `10` rows in the worst-20 score `0.333–0.500`.
- All three Victorian living rooms (`sg_200`, `sg_201`, `sg_203`) left the `0.0` error list, and mosque ablution areas (`sg_097`, `sg_098`) are now classified as `temple_place_of_worship` (only `sg_100` remains misclassified as `kitchen_dining`).
- Every single wartime/funeral/hospital photo appearing in the worst-20 tag list (`sg_238`, `sg_240`, `sg_250`, `sg_265`, `sg_274`, `sg_241`, `sg_237`, `sg_255`, `sg_239`, `sg_252`, `sg_253`) is **caught by the v2 safety filter (`pred_sens_thr95 = 1`)** before reaching the feed.
- **Google Drive Sync Status:**
  - **Already uploaded & verified on `MyDrive/DAP-Echo/`** (inputs for Colab run): `data/sg_train_split/{attribution,labels_prefilled}.csv`, `data/sg_safety_topup/{attribution,labels_prefilled}.csv`, `embeddings_cache/mobileclip_s1_sg_train_split.npz`, `embeddings_cache/mobileclip_s1_sg_safety_topup.npz`.
  - **Auto-populated when you run [05_cv_model_v2.ipynb](../../ml/cv/05_cv_model_v2.ipynb) in Colab** *(raw JPEGs not needed; prints a byte-size manifest at the end)*:
    - `checkpoints/cv_v2_heads.npz`, `checkpoints/bandit_features_schema.json`, `checkpoints/local_test_bandit_features.npz`
    - `benchmarks/week4_v2/gate2_v2_val.csv`, `gate3_v2_local_test.csv`, `gate3_v2_safety_ablation.csv`, `v2_worst20_errors.csv`

---

## Recommender (Coen)
- **Status:** Pending update from Coen's branch (`origin/coen`).
- **Artifacts / Links:** `ml/recommender/`

---

## UI/UX (Shan He)
- **Status:** Pending update.
- **Artifacts / Links:** —

---

## Open Questions & Blockers
- [ ] **Max:** Run [ml/cv/05_cv_model_v2.ipynb](../../ml/cv/05_cv_model_v2.ipynb) in Colab to populate `MyDrive/DAP-Echo/benchmarks/week4_v2/` and `MyDrive/DAP-Echo/checkpoints/` (all 6 required input files are already uploaded).
- [ ] **Max:** Spot-check ~20–30 rows of AI-assisted `local_test_set/labels.csv` and restrict `MyDrive/DAP-Echo/` Drive sharing before adding personal family photos.
- [ ] **Max & Rae (CV v3 / Sem 2 W1–W3):** Execute the [ml/cv/nextSteps.md](../../ml/cv/nextSteps.md) v3 plan — add Openverse/Wikimedia `void_deck_hdb` (`50–60`), SG `kampong` (`25–30`), indoor SG `event_hall_restaurant` (`35–40`), hospital exteriors (`40–50`), Asian funeral wakes (`25–30`), safe vintage B&W & SG tiled/concrete hard negatives (`90–120`), switch to 3 per-flag safety heads + capped residual scene shrinkage (`alpha <= 0.6`), and add the Sem 2 W1 era-estimation head (`biglam/dating-historical-color-images` + DEW-B).
- [ ] **Max & Coen:** Swap `checkpoints/local_test_bandit_features.npz` (v2) into Simulator v1 / Week 4 bandit runs and mirror `bandit_features_schema.json` into SQLite schema design.
