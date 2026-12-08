# Echo Computer Vision (Winter Week 1)

This folder holds the Colab-ready CV notebooks and local test-set labelling kit for **Echo**.

## Contents

1. **[01_encoder_benchmark.ipynb](01_encoder_benchmark.ipynb)** — Benchmarks candidate on-device encoders (**MobileCLIP-S0/S1**, **SigLIP-B/16**, **MobileNetV3-Large**, plus **CLIP ViT-B/32** reference) on parameter count, FP32/INT8 size, CPU/GPU latency, ONNX exportability, and qualitative zero-shot tagging. Saves `encoder_benchmark_results.csv` to Google Drive.
2. **[02_data_pipelines.ipynb](02_data_pipelines.ipynb)** — Sets up the shared Google Drive folder structure, downloads reminiscence-relevant subsets of **Open Images V7** (via FiftyOne) and **Places365** (256×256 small split), generates clean CSV manifests, and smoke-tests a PyTorch `Dataset` loader.
3. **[labelling/](labelling/)** — Schema and validation kit for the 200–300 photo Singapore/family local test set:
   - `taxonomy.json` — Allowed labels for `scene`, `objects`, `era`, `life_stage`, `sensitive_flags`, and `source`.
   - `labels_template.csv` — Import directly into Google Sheets in your shared Drive to start labelling.
   - `validate_labels.py` — Checks your exported `labels.csv` against `taxonomy.json` and reports label counts and progress toward 200–300 photos.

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

## Quick Start (Colab)

1. Open `02_data_pipelines.ipynb` in Google Colab (T4 GPU runtime) and run all cells to initialize `MyDrive/DAP-Echo/` and download the Open Images & Places365 subsets.
2. Open `01_encoder_benchmark.ipynb` in Google Colab (T4 GPU runtime) and run all cells to generate the Week 1 preliminary model shortlist.
3. Upload `labelling/labels_template.csv` to `MyDrive/DAP-Echo/data/local_test_set/` as a Google Sheet, start adding & labelling photos in `images/`, and validate periodically:
   ```bash
   python3 ml/cv/labelling/validate_labels.py path/to/labels.csv
   ```
