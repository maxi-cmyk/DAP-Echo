# Winter Week 2 Progress (Milestone 1)

**Period:** 2026-12-15 – 2026-12-21 *(Max completing CV track before Dec 19 travel)*  
**Milestone / Target:** **Milestone 1** — Labelled `200–300` photo local test set; zero-shot CLIP tagger baseline & CV model v1 (Max); synthetic user simulator v1 & random/popularity recommender baselines (Coen).  
**Team Availability:** Shan He back Dec 16; Rae overseas; Max overseas from Dec 19.

---

## Platform
- **Done:** *(No platform work scheduled for Week 2 — resumes Week 3 with Shan He)*
- **Artifacts / Links:** [001 — Platform & Playtest Distribution](../decisions/001-platform-and-distribution.md)

---

## CV (Max — Zero-Shot Baseline & CV Model v1)

- **Status:** **Milestone 1 CV complete** (`03` and `04` finished on Colab T4 GPU with `N = 266` visually-reviewed `local_test_set` photos; Gate 1–4 CSVs and checkpoints saved in Drive). *Note: `labels.csv` is AI-assisted visual labelling from contact sheets — pending Max's 20–30 photo human spot-check.*
- **Done:**
  - [x] Built stdlib Wikimedia Commons Singapore photo fetcher ([ml/cv/fetch_sg_images.py](../../ml/cv/fetch_sg_images.py)) covering 25 verified categories across all 13 scenes, 1950s–1980s eras, and sensitive flags
  - [x] Built zero-shot baseline notebook ([ml/cv/archive/03_zeroshot_baseline.ipynb](../../ml/cv/archive/03_zeroshot_baseline.ipynb))
  - [x] Built CV Model v1 training & PCA export notebook ([ml/cv/archive/04_train_heads_v1.ipynb](../../ml/cv/archive/04_train_heads_v1.ipynb))
  - [x] Assembled & visually labelled `266`-photo held-out `local_test_set` (`279` fetched to Drive, `13` non-photo/off-topic scans dropped; `MyDrive/DAP-Echo/data/local_test_set/labels.csv`)
  - [x] Passed Gate 1 validation ([validate_labels.py](../../ml/cv/labelling/validate_labels.py) exit `0`, zero train/test overlap)
  - [x] Ran zero-shot baseline across `CLIP-ViT-B/32`, `MobileCLIP-S1`, and `SigLIP-B/16` on both Gate 2 (val) and Gate 3 (`local_test_set`) (`03_zeroshot_baseline.ipynb`)
  - [x] Cached `MobileCLIP-S1` embeddings, trained linear scene (`10` Places365 classes) & object (`7` active Open Images classes) heads, fitted `32D`/`64D` PCA, and exported all Gate 2–4 CSVs & checkpoints (`04_train_heads_v1.ipynb`)
  - [x] Confirmed `MobileCLIP-S1` as locked primary encoder ([002-cv-encoder-shortlist.md](../decisions/002-cv-encoder-shortlist.md)), froze CV-to-bandit handoff contract for Coen ([003-cv-to-bandit-handoff.md](../decisions/003-cv-to-bandit-handoff.md)), and scoped Week 4 fine-tuning plan ([ml/cv/nextSteps.md](../../ml/cv/nextSteps.md))

### 1. Gate 1 — Local Test Set Coverage & Hygiene

| Check | Target | Actual | Notes |
| :--- | :--- | :---: | :--- |
| Total labelled photos (`N`) | `200–300` | **`266`** | `95%` CI half-width on `p=0.70`: **`±5.5%`** *(AI-assisted visual review; pending human spot-check)* |
| Source mix (`public_sg` / `personal_family` / `nlb_nas`) | `~140 / ~40+ / ~20+` | `266 / 0 / 0` | Wikimedia Commons CC/PD (includes `39` 1950s & `16` 1960s archival SG/family photos); NAS/NLB skipped due to ~14-day clearance wait |
| Scene classes with `>= 10` photos | `>= 10 / 13` | **`13 / 13`** | Lowest-count scene: `kampong` (`12`) |
| `sensitive_flags != none` positives | `>= 10` | **`43`** | `war_occupation: 20`, `funeral_grief: 12`, `hospital_illness: 11` |
| Corrupt or `< 224×224` images dropped | Logged (`0` in final set) | `0` corrupt (`13` off-topic scans dropped pre-export) | Grayscale images auto-converted to RGB in `03`/`04` |
| `validate_labels.py` status | Exit `0` | **Exit `0`** | All `266` rows match `taxonomy.json` |

### 2. Gate 2 — In-Domain Validation Split (`80/20` Holdout, `seed=42`)

| Task & Dataset (`20%` Val Split) | Train / Val N | MobileCLIP-S1 (Zero-Shot) | CV Model v1 (Linear Head) | Delta |
| :--- | :---: | :---: | :---: | :---: |
| **Scene Top-1 Acc** (Places365 → `10` Echo scenes) | `2240 / 560` | `0.7625` | `0.8357` | `+0.0732` |
| **Scene Top-3 Acc** (Places365 → `10` Echo scenes) | `2240 / 560` | `0.9411` | `0.9750` | `+0.0339` |
| **Object Macro mAP** (Open Images, `7` trained classes) | `1197 / 303` | `0.6453` | `0.8494` | `+0.2041` |
| **Object Macro F1** (val-tuned threshold) | `1197 / 303` | — | `0.8489` | — |

**Zero-shot encoder comparison (same val splits):**

| Model | Places Top-1 | Places Top-3 | OI Macro mAP (zero-shot `03` run) |
| :--- | :---: | :---: | :---: |
| CLIP-ViT-B/32 | `0.7393` | `0.9196` | `0.6534` |
| MobileCLIP-S1 | `0.7625` | `0.9411` | `0.6271` |
| SigLIP-B/16 | `0.7196` | `0.9196` | `0.6737` |

**Reading:** the linear heads clearly beat zero-shot in-domain (largest gain on objects). MobileCLIP-S1 zero-shot already beats CLIP-B/32 and SigLIP-B/16 on scenes. For objects its zero-shot mAP is slightly lower than the other two. The `0.6271` (`03`, all mapped objects) and `0.6453` (`04`, `7` trained classes) differ because they cover different class sets. These are in-domain Western-dataset numbers, so they do **not** show Singapore performance (Gate 3).

### 3. Gate 3 — Held-Out Local Test Set (`local_test_set`, `N = 266`, Milestone 1 Headline Results)

| Metric (Evaluated on `local_test_set`) | CLIP-ViT-B/32 (ZS Baseline) | SigLIP-B/16 (ZS Ceiling) | MobileCLIP-S1 (Zero-Shot) | CV Model v1 (MobileCLIP-S1 + Linear) | RQ1 / M1 Target |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Scene Top-1 Acc (`10` covered scenes)** | `0.6134` | `0.5773` | `0.6031` | `0.4845` *(Western overfit)* | Beat CLIP-B/32 ZS *(missed)* |
| **Scene Top-1 Acc (all `13` scenes)** | `0.5150` | `0.5113` | `0.5113` | `0.3684` | Quantifies SG gap |
| **Scene Top-3 Acc (all `13` scenes)** | `0.7857` | `0.8045` | **`0.8271`** | `0.6692` | — |
| **SG-Only Scene Acc (`void_deck_hdb`, `kampong`)** | `0.6786` | `0.6429` | **`0.7143`** | `0.7143` *(ZS fallback)* | Baseline for W4 |
| **Object Macro mAP (`9` mapped objects)** | `0.6059` | `0.6080` | **`0.6879`** | `0.5985` (`0.5151` on `7` active) | Beat CLIP-B/32 ZS *(S1 ZS beats; linear lags)* |
| **Object R-Precision@3 (`9` mapped objects)** | `0.7749` | `0.8258` | `0.7879` | **`0.9426`** (`0.9605` on `7` active) | — |
| **Life-Stage Macro mAP (`8` tags, ZS in v1)** | `0.4455` | **`0.5491`** | `0.5112` | `0.5112` *(same as S1 ZS)* | — |
| **Combined Raw `Precision@5` (`23` obj + life tags)** | `0.2827` | `0.2669` | `0.3023` | **`0.3398`**\* | Capped by `<5` true tags/photo |
| **Combined `R-Precision@5` (`hits@5 / min(5, \|truth\|)`)** | `0.7159` | `0.6310` | `0.7786` | **`0.8502`**\* | **`>= 0.70` & beat ZS (PASS)** |
| **Combined `Recall@5` (`23` obj + life tags)** | `0.7140` | `0.6289` | `0.7769` | **`0.8482`**\* | — |
| **Safety `sensitive_flags` Recall / FPR** | `0.9767 / 0.5381` | `0.8837 / 0.2825` | `0.9070 / 0.4888` | `0.9070 / 0.4888` *(S1 ZS)* | High recall met (`90.7%`); FPR high |

*\*v1 combined tag ranking uses validation-set z-score standardization across the trained object linear head and zero-shot cultural/life-stage prompts (implemented in [04_train_heads_v1.ipynb](../../ml/cv/archive/04_train_heads_v1.ipynb)). Note: `wedding_attire` and `musical_instrument` have `0` positives in `local_test_set` and are omitted from macro mAP.*

**Key Gate 3 Takeaway:**
- **What worked:** Calibrated v1 top-K tag ranking decisively beats every zero-shot baseline (**`R-Precision@5 = 0.8502`** vs `0.7159` CLIP-B/32 and `0.7786` MobileCLIP-S1 ZS; **`Object R-Precision@3 = 0.9426`**).
- **What failed (important domain-shift finding):** The Places365 linear scene head gained `+7.3 pts` in-domain (Gate 2) but **dropped `-11.9 pts` out-of-domain** on Singapore photos (`0.6031` → `0.4845`). Training a linear head solely on Western Places365 overfits to Western architectural/dining cues; `MobileCLIP-S1` zero-shot is strictly better for scenes right now (`0.8271` Top-3 across all 13 scenes, `0.7143` on `void_deck_hdb` + `kampong`).

### 4. Gate 4 — Bandit Feature Handoff (PCA on Frozen `MobileCLIP-S1` Embeddings)

| Artifact | Fit Split | Explained Variance (Train / Val / Local Test) | Pairwise Cosine Sim Spearman $\rho$ (Val / Local Test) | Drive Path |
| :--- | :--- | :---: | :---: | :--- |
| **`pca_32.npz`** | Places365 + Open Images train (`0` test leakage), `n=3437` | `52.0% / 50.8% / 44.5%` | `0.864 / 0.803` | `MyDrive/DAP-Echo/checkpoints/pca_32.npz` |
| **`pca_64.npz`** | Places365 + Open Images train (`0` test leakage), `n=3437` | `66.5% / 64.6% / 59.8%` | `0.880 / 0.847` | `MyDrive/DAP-Echo/checkpoints/pca_64.npz` |

*Gate 4 recommendation:* **`pca_64.npz`** holds up much better under Singapore domain shift (`59.8%` explained variance and `ρ = 0.847` on `local_test_set` vs `44.5%` / `0.803` for `pca_32.npz`). Both checkpoints plus `local_test_bandit_features.npz` and `bandit_features_schema.json` are exported in `MyDrive/DAP-Echo/checkpoints/` for Coen.

### 5. Error Analysis & Findings for Week 4 Fine-Tuning
- **Systematic failure modes observed on `local_test_set` (`v1_worst20_errors.csv`):**
  1. **Western Places365 domain shift on the linear scene head:** Linear scene Top-1 dropped from `0.8357` (Places365 val) to `0.4845` (Singapore `local_test_set`). Mosque ablution areas (`sg_097`, `sg_100`, `sg_101`) were misclassified as `school_classroom`/`kitchen_dining`, and outdoor/architectural scenes drifted toward Western classes.
  2. **1940s–1950s B&W / sepia archival & WWII photos (`8` of worst 20):** e.g., `sg_238`, `sg_240`, `sg_242`, `sg_247`, `sg_248`, `sg_249`, `sg_250`, `sg_143` — the tagger hallucinates `childhood`/`family_group`/`school_days` on vintage B&W imagery because monochrome aesthetics correlate with old family albums in CLIP pretraining.
  3. **High false-positive rate on zero-shot safety filtering (`48.9%` FPR at `90.7%` recall):** `MobileCLIP-S1` catches 39/43 sensitive photos but flags nearly half of safe photos, whereas `SigLIP-B/16` achieves `28.3%` FPR at `88.4%` recall — indicating zero-shot prompt calibration alone is too noisy for safety.
- **Decision for Week 4 (with Rae):**
  1. Use **`MobileCLIP-S1` zero-shot (or a residual blend `α * linear + (1-α) * zs`) for scenes** until we collect a separate `300–500` image Singapore training split (strictly disjoint from `local_test_set`).
  2. Add **prompt ensembling + a dedicated calibrated binary safety head** (or threshold tuning) to bring `sensitive_flags` FPR below `15%` while keeping recall `>= 90%`.
  3. Add vintage B&W augmentation / era-aware prompts so 1950s photos stop triggering false `family_group`/`childhood` tags.

- **Artifacts / Links:**
  - Decisions: [002 — CV Encoder Shortlist & Selection](../decisions/002-cv-encoder-shortlist.md), [003 — CV-to-Bandit Feature Handoff](../decisions/003-cv-to-bandit-handoff.md)
  - Week 4 Fine-Tuning Plan: [ml/cv/nextSteps.md](../../ml/cv/nextSteps.md)
  - Fetcher & Notebooks: [ml/cv/fetch_sg_images.py](../../ml/cv/fetch_sg_images.py), [ml/cv/archive/03_zeroshot_baseline.ipynb](../../ml/cv/archive/03_zeroshot_baseline.ipynb), [ml/cv/archive/04_train_heads_v1.ipynb](../../ml/cv/archive/04_train_heads_v1.ipynb)
  - Drive outputs: `MyDrive/DAP-Echo/benchmarks/week2_v1/`, `MyDrive/DAP-Echo/checkpoints/`

---

## Recommender (Coen — Simulator v1 & Baselines)
- **Status:** Not started / Pending update
- **Done:** *(Coen to log synthetic Echo simulator v1 + random & popularity baseline metrics)*
- **Metrics / Findings:** `TBD`
- **Artifacts / Links:** `ml/recommender/`

---

## UI/UX
- **Done:** *(Scheduled for Winter Week 3 — Shan He)*
- **Artifacts / Links:** —

---

## Open Questions & Blockers
- [ ] **Max:** Spot-check ~20–30 rows of AI-assisted `MyDrive/DAP-Echo/data/local_test_set/labels.csv` in Google Sheets (and optionally add a few `wedding_attire` / `musical_instrument` / personal family photos after restricting Drive sharing).
- [ ] **Max:** Restrict `MyDrive/DAP-Echo/` sharing (currently "anyone with link — editor" on Drive) to Rae, Coen, and Shan He before any personal family photos go in.
- [ ] **Max & Coen:** Confirm **`pca_64.npz`** (`59.8%` var / `ρ=0.847` on `local_test_set`) and exact concatenated bandit feature vector layout (`[PCA_64, scene_probs(10), object_probs(15), life_stage_scores(8)]`) for Simulator v1 / Week 3 tests.
- [ ] **Max & Rae (for Week 4):** Address the Gate 3 Places365 linear scene head domain-shift drop (`0.603` ZS → `0.485` linear) via a disjoint `300–500` SG training split + residual ZS blend, and add a calibrated safety head to cut `sensitive_flags` FPR from `48.9%` to `< 15%`.
