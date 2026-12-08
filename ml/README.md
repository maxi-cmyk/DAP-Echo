# Echo ML Workspace

All ML training and offline evaluation run in **Google Colab (GPU runtime)** with datasets, cached embeddings, and checkpoints stored in the shared team **Google Drive**.

## Folders

- `cv/` — Encoder benchmarks (MobileCLIP, small SigLIP, MobileNet), FiftyOne/Places365 data pipelines, tagger heads (scene, object, era, life stage), and TFLite/ONNX export scripts.
- `recommender/` — Contextual bandit prototypes (Linear Thompson Sampling, LinUCB), random/popularity baselines, synthetic Echo user simulator, and KuaiRec offline replay evaluation.

## Guidelines

- Save cleaned notebooks here for version control; clear large inline outputs if a notebook gets bulky.
- Do **not** commit raw images, personal/Singapore test-set photos, or model weights (`.pt`, `.tflite`, `.onnx`) — these are gitignored and belong in Google Drive.
