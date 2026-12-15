# CV Next Steps — Winter Week 2 (Milestone 1)

**Branch:** `cv/week1-benchmark-and-data` (cut `cv/week2-baseline-and-heads` from here or `main` once merged)  
**Deadline:** Before **Dec 19** (Max overseas Dec 19–28)  
**Milestone 1 Exit Criteria:** Labelled 200–300 photo local test set + zero-shot tagger baseline metrics recorded + CV model v1 (scene & object heads) + 32D/64D PCA artifacts ready for Coen.

---

## 1. Current State (Verified)

- **Encoder shortlist locked** ([docs/decisions/002-cv-encoder-shortlist.md](../../docs/decisions/002-cv-encoder-shortlist.md)):
  - Primary: **MobileCLIP-S1** (21.5M params, ~20.5 MB INT8, 512-dim, zero-shot capable).
  - Baselines: **CLIP-ViT-B/32** (proposal reference) and **SigLIP-B/16** (upper-bound check).
- **Datasets in Google Drive** (`MyDrive/DAP-Echo/data/`):
  - `open_images/manifest_w1.csv` — **1,500 images** across 24 classes.
  - `places365/places365_reminiscence_val.tar` + `manifest_reminiscence_val.csv` — **5,300 images** across 53 scenes.
- **Labelling kit ready:** `labelling/taxonomy.json`, `labelling/labels_template.csv`, `labelling/validate_labels.py`.

---

## 2. Existing Code & Data Gotchas (Ponytail Audit)

Fix these when writing Week 2 notebooks — do not work around them blindly:

1. **Places365 `image_path` points to ephemeral Colab SSD (`/content/tmp_places365/filtered/...`)**
   - Those files disappear when a Colab runtime resets.
   - **Fix:** At the top of `03` and `04`, unpack `places365_reminiscence_val.tar` to `/content/tmp_places365/filtered` (takes ~3s) before loading `manifest_reminiscence_val.csv`.
2. **Places365 keyword filter pulled noisy classes (53 scenes)**
   - Substring matching included `galley`, `zen_garden`, `japanese_garden`, `supermarket`, `beach_house`, plus `mosque/outdoor` (contains `/`).
   - **Fix:** Filter `manifest_reminiscence_val.csv` in-memory to an explicit allowlist of ~12–15 Echo-relevant scenes (mapped cleanly toward `taxonomy.json`) before training the scene head.
3. **Open Images class imbalance (1,500 samples / 24 classes)**
   - Rare classes (e.g., `Musical instrument`, `Tea`) may have very few positives.
   - **Fix:** Print per-class positive counts in `04` and pass `pos_weight` (or drop classes with `< 15` positives) before training the multi-label head.
4. **Ignore Week 1 `onnx_export_ok = False` and `MobileCLIP-S0` skip**
   - `MobileCLIP-S0` isn't in this `open_clip` build; `MobileCLIP-S1` is already small enough.
   - ONNX/TFLite export failed only because `onnxscript` wasn't installed — export belongs in **Sem 2 Week 6**, not Week 2.
5. **Preprocessing rules from [Team30_EDA.ipynb](../Team30_EDA.ipynb)**
   - Always `.convert("RGB")` (handles 1-channel B&W 1930s–1960s archival photos) and skip corrupted or `< 224×224` px images in `03` and `04`.

---

## 3. What We're Skipping in Week 2 (YAGNI)

- **No custom `ipywidgets` labelling UI** — label in Google Sheets using `labels_template.csv` alongside your Drive folder, then validate with `validate_labels.py`.
- **No ONNX / TFLite export or `reparameterize_model()` benchmarking** — save for Sem 2 Week 6.
- **No MLP hyperparameter sweeps or fine-tuning the backbone** — frozen MobileCLIP-S1 embeddings + a single linear probe (`LogisticRegression` or `nn.Linear`) is fast, hard to overfit, and enough for CV model v1 (fine-tuning is Week 4 with Rae).
- **No Date Estimation in the Wild download yet** — era head is **Sem 2 Week 1**.

---

## 4. Lean Week 2 Execution Plan (In Order)

### Step 1 — Assemble & Label Local Test Set (Target: 200 photos minimum, 300 ideal)
- **Auto-fetch ~140 CC-licensed Singapore photos** using a small Wikimedia Commons API script (`ml/cv/fetch_sg_images.py`, ~40 lines stdlib) covering hawker centres, street food, HDB/void decks, wet markets, shophouses, temples/mosques/churches, parks/beaches, and SG festivals. Log filename + license + author + year to `attribution.csv` in Drive.
- **Top up ~60–100 photos** into `MyDrive/DAP-Echo/data/local_test_set/images/`:
  - ~40–60 family/home/wedding/childhood photos (Unsplash/Pexels CC0 or consenting personal photos — keep strictly in private Drive).
  - ~20–30 vintage SG / sensitive-topic photos (NLB Reminiscence Library Package via `aic.sg`, NAS Archives Online — private research use only; include ~10 sensitive-topic examples to test the safety blocklist).
- **Label in Google Sheets** (`labels_template.csv`), export as `MyDrive/DAP-Echo/data/local_test_set/labels.csv`, and validate:
  ```bash
  python3 ml/cv/labelling/validate_labels.py path/to/labels.csv --images-dir path/to/images
  ```

### Step 2 — Zero-Shot Tagger Baseline (`ml/cv/03_zeroshot_baseline.ipynb`)
- Run **MobileCLIP-S1**, **CLIP-ViT-B/32 (proposal baseline)**, and **SigLIP-B/16** zero-shot on `local_test_set/labels.csv` (and Places365/Open Images val splits).
- Compute & save `MyDrive/DAP-Echo/benchmarks/milestone1_zeroshot_baseline.csv`:
  - **Precision@5** on objects & life-stage tags (RQ1 target: `>= 0.70`).
  - **Top-1 / Top-5 accuracy** on scenes.
  - **Recall** on `sensitive_flags` (safety check).
  - Top failure cases on Singapore-specific scenes (informs Week 4 fine-tuning).

### Step 3 — Cached Embeddings + CV Model v1 (`ml/cv/04_train_heads_v1.ipynb`)
- Extract & save **MobileCLIP-S1** (512-dim) embeddings once to `MyDrive/DAP-Echo/embeddings_cache/`:
  - `places365_val.npz`, `open_images_w1.npz`, `local_test_set.npz`.
- Train two simple linear heads on frozen embeddings (train/val split):
  - **Scene head** (Cross-Entropy on filtered Places365 scenes).
  - **Object multi-label head** (BCEWithLogits on Open Images V7 classes).
- Fit **32D and 64D PCA** (`sklearn.decomposition.PCA`) on cached embeddings and save `pca_32.npz` / `pca_64.npz` for Coen's contextual bandit.
- Save checkpoints to `MyDrive/DAP-Echo/checkpoints/` and compare **CV model v1** vs. **zero-shot baseline** on the same metrics.

### Step 4 — Milestone 1 Handoff (Before Dec 19)
- Record final Milestone 1 numbers in `docs/milestone1-cv-baseline.md`.
- Confirm `MyDrive/DAP-Echo/` is shared with **Rae**, **Coen**, and **Shan He** (tell them to *Add shortcut to Drive* → `MyDrive/DAP-Echo`).
- Commit and push `cv/week2-baseline-and-heads` (and merge Week 1/2 into `main` once checked).
