# Echo Computer Vision (Winter Weeks 1–4)

This folder holds the active CV Model v2 notebook, Wikimedia Singapore dataset fetcher, local test-set labelling kit, and archived Week 1–2 notebooks for **Echo**.

## Contents

1. **[05_cv_model_v2.ipynb](05_cv_model_v2.ipynb)** — Week 4 (latest): Disjoint SG `LogisticRegression` scene head + multi-prompt SG zero-shot prompts, calibrated safety head (+3,437 Places365/OI safe negatives + contrastive anchors), `oi_va`-tuned object LR+ZS blend, pure-NumPy `cv_v2_heads.npz`, and drop-in ADR 003 bandit features.
2. **[fetch_sg_images.py](fetch_sg_images.py)** — Pure-stdlib Wikimedia Commons fetcher with `gcmcontinue` pagination, `--exclude-csv`, and `--split {test,train}` (`52` train categories) for disjoint CC-licensed SG scenes and safety splits.
3. **[nextSteps.md](nextSteps.md)** — Week 4 CV Model v2 plan & completion summary (+ Sem 2 W1 follow-ups).
4. **[labelling/](labelling/)** — Schema (`taxonomy.json`), Google Sheets template (`labels_template.csv`), and CSV validator (`validate_labels.py`).
5. **[archive/](archive/README.md)** — Week 1–2 notebooks (`01_encoder_benchmark.ipynb`, `02_data_pipelines.ipynb`, `03_zeroshot_baseline.ipynb`, `04_train_heads_v1.ipynb`).

## Shared Google Drive Layout

Create `MyDrive/DAP-Echo/` in Google Drive and share it with **Rae**, **Coen**, and **Shan He** (ask teammates to click **Add shortcut to Drive** → `MyDrive/DAP-Echo` so the Colab paths work unchanged for everyone):

```text
MyDrive/DAP-Echo/
├── benchmarks/
│   ├── week1_encoders/          # Output CSVs from archive/01_encoder_benchmark.ipynb
│   ├── week2_v1/                # Milestone 1 Gate 2–4 CSVs
│   └── week4_v2/                # Week 4 CV v2 Gate 2–3 CSVs & worst-20 errors
├── checkpoints/                 # pca_32/64.npz, cv_v2_heads.npz, bandit features & schema
├── embeddings_cache/            # Precomputed MobileCLIP-S1 embeddings (.npz)
└── data/
    ├── open_images/             # FiftyOne subset + manifest_w1.csv
    ├── places365/               # Places365 small split + manifest_reminiscence_val.csv
    ├── date_estimation/         # Tentative Date Estimation in the Wild (Sem 2 W1)
    ├── nlb_nas/                 # NLB Reminiscence Package / NAS PictureSG images
    ├── sg_train_split/          # Disjoint Wikimedia SG + safety train split (fetch_sg_images.py --split train)
    └── local_test_set/
        ├── images/              # 266 frozen SG / heritage test photos (NEVER commit to Git)
        └── labels.csv           # Validated via validate_labels.py
```

## Quick Start (Colab & Local)

1. **Fetch disjoint SG training split (already cached once generated):**
   ```bash
   python3 ml/cv/fetch_sg_images.py --out-dir path/to/sg_train_split --target 520 --exclude-csv path/to/local_test_set/attribution.csv --split train
   ```
2. **Run CV Model v2 notebook (`05_cv_model_v2.ipynb`):**
   - In Google Colab, run all cells (mounts `MyDrive/DAP-Echo/`).
   - Locally, set `ECHO_DRIVE_ROOT=path/to/drive_mirror` before executing.
3. Latest results are recorded in [docs/progress-tracker/winter-w4.md](../../docs/progress-tracker/winter-w4.md) (baseline: [winter-w2.md](../../docs/progress-tracker/winter-w2.md)).
