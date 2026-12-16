# Echo Computer Vision (Winter Weeks 1–2)

This folder holds the Colab-ready CV notebooks, dataset fetchers, and local test-set labelling kit for **Echo**.

## Contents

1. **[01_encoder_benchmark.ipynb](01_encoder_benchmark.ipynb)** — Week 1: Benchmarks candidate on-device encoders (**MobileCLIP-S1**, **SigLIP-B/16**, **MobileNetV3-Large**, plus **CLIP ViT-B/32** reference).
2. **[02_data_pipelines.ipynb](02_data_pipelines.ipynb)** — Week 1: Initializes `MyDrive/DAP-Echo/`, downloads **Open Images V7** (`1,500`) and **Places365** (`5,300`) subsets, and exports CSV manifests.
3. **[fetch_sg_images.py](fetch_sg_images.py)** — Week 2: Pure-stdlib Wikimedia Commons fetcher for CC-licensed Singapore scenes (`hawker_kopitiam`, `void_deck_hdb`, `kampong`, `wet_market`, etc.) with `attribution.csv` and prefilled labels.
4. **[03_zeroshot_baseline.ipynb](03_zeroshot_baseline.ipynb)** — Week 2 (Milestone 1): Runs zero-shot baseline across **CLIP-ViT-B/32**, **MobileCLIP-S1**, and **SigLIP-B/16** (Gates 1–3).
5. **[04_train_heads_v1.ipynb](04_train_heads_v1.ipynb)** — Week 2 (Milestone 1): Extracts/caches `MobileCLIP-S1` embeddings, trains linear scene (`10` classes) & object (`7+` active classes) heads, fits leak-free `32D`/`64D` PCA, and exports checkpoints/benchmarks (Gates 2–4).
6. **[nextSteps.md](nextSteps.md)** — Winter Week 4 CV Model v2 fine-tuning plan (driven by Week 2 Gate 3 error analysis).
7. **[labelling/](labelling/)** — Schema (`taxonomy.json`), Google Sheets template (`labels_template.csv`), and CSV validator (`validate_labels.py`).

## Shared Google Drive Layout

Create `MyDrive/DAP-Echo/` in Google Drive and share it with **Rae**, **Coen**, and **Shan He** (ask teammates to click **Add shortcut to Drive** → `MyDrive/DAP-Echo` so the Colab paths work unchanged for everyone):

```text
MyDrive/DAP-Echo/
├── benchmarks/
│   └── week1_encoders/          # Output CSVs from 01_encoder_benchmark.ipynb
├── checkpoints/                 # Trained tag head weights (Week 2+)
├── embeddings_cache/            # Precomputed image embeddings (Week 2+)
└── data/
    ├── open_images/             # FiftyOne subset + manifest_w1.csv
    ├── places365/               # Places365 small split + manifest_reminiscence_val.csv
    ├── date_estimation/         # Tentative Date Estimation in the Wild (Sem 2 W1)
    ├── nlb_nas/                 # NLB Reminiscence Package / NAS PictureSG images
    └── local_test_set/
        ├── images/              # 200–300 local SG / family photos (NEVER commit to Git)
        └── labels.csv           # Exported from Google Sheets (validated via validate_labels.py)
```

## Quick Start (Colab & Local)

1. **Week 1 (Done):** `02_data_pipelines.ipynb` + `01_encoder_benchmark.ipynb`.
2. **Week 2 — Assemble & label `local_test_set` (`200–300` photos):**
   ```bash
   python3 ml/cv/fetch_sg_images.py --out-dir /tmp/sg_test_set --target 150
   ```
   Upload `images/` + top up family/archival photos in `MyDrive/DAP-Echo/data/local_test_set/`, label in Google Sheets, export `labels.csv`, and validate:
   ```bash
   python3 ml/cv/labelling/validate_labels.py path/to/labels.csv --images-dir path/to/images
   ```
3. **Week 2 — Run Milestone 1 notebooks in Google Colab (T4 GPU runtime):**
   - Run `03_zeroshot_baseline.ipynb` (Gates 1–3 zero-shot baseline).
   - Run `04_train_heads_v1.ipynb` (caches embeddings, trains v1 linear heads, fits `32D`/`64D` PCA, evaluates Gates 2–4).
4. Record the output numbers in [docs/progress-tracker/winter-w2.md](../../docs/progress-tracker/winter-w2.md).
