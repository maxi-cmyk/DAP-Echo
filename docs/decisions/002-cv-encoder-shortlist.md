# 002 — CV Encoder Shortlist & Selection

**Status:** Confirmed in Winter Week 2 (**MobileCLIP-S1** locked as primary encoder)  
**Owner:** Max  
**Notebooks:** [ml/cv/archive/01_encoder_benchmark.ipynb](../../ml/cv/archive/01_encoder_benchmark.ipynb) (speed/size), [ml/cv/archive/03_zeroshot_baseline.ipynb](../../ml/cv/archive/03_zeroshot_baseline.ipynb) & [ml/cv/archive/04_train_heads_v1.ipynb](../../ml/cv/archive/04_train_heads_v1.ipynb) (Gate 2–4 accuracy)  
**Raw results:** [ml/cv/week1_encoder_benchmark_results.csv](../../ml/cv/week1_encoder_benchmark_results.csv), `MyDrive/DAP-Echo/benchmarks/week2_v1/`

---

## 1. Benchmark Results (Google Colab — CPU & T4 GPU)

| Model | Library | Zero-Shot Text? | Input (px) | Emb Dim | Vision Params | FP32 (MB) | FP16 (MB) | Est. INT8 (MB) | CPU Latency (ms/img) | GPU Latency (ms/img) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **MobileCLIP-S1** | `open_clip` (`datacompdr`) | Yes | 256 | 512 | **21.54 M** | 82.2 | 41.1 | **20.5** | 356.6* | 30.6 |
| **CLIP-ViT-B/32 (ref)** | `open_clip` (`openai`) | Yes | 224 | 512 | 87.85 M | 335.1 | 167.6 | 83.8 | 193.4 | 6.7 |
| **SigLIP-B/16** | `open_clip` (`webli`) | Yes | 224 | 768 | 92.88 M | 354.3 | 177.2 | 88.6 | 472.4 | 13.5 |
| **MobileNetV3-Large** | `timm` | No | 224 | 1280 | **4.20 M** | 16.0 | 8.0 | **4.0** | **21.8** | 6.5 |

*\*Notes on raw numbers:*
1. **MobileCLIP-S1 CPU latency (unfused):** MobileCLIP uses multi-branch reparameterizable conv blocks (`FastViT` / `MCi`). In default PyTorch `eval()` mode, branches are not yet fused; calling `reparameterize_model()` before export collapses them into single convs and substantially reduces inference latency.
2. **ONNX export flag:** PyTorch 2.6+ in Colab switched `torch.onnx.export` to the dynamo exporter by default (which requires `onnxscript` or `dynamo=False`). Exportability will be re-verified in Week 2 / Sem 2 Week 6 alongside `ai-edge-torch` (TFLite / LiteRT).
3. **`MobileCLIP-S0`:** Not listed under the `datacompdr` tag in this `open_clip` build; `MobileCLIP-S1` is already compact enough (~20.5 MB INT8) for mobile APK bundling.

---

## 2. Preliminary Model Shortlist

### 1. Primary On-Device Candidate — **MobileCLIP-S1**
- **Why:** **4× smaller** than CLIP-ViT-B/32 and SigLIP-B/16 (~20.5 MB INT8 / 41.1 MB FP16), 512-dim embeddings (cleanly reducible to 32–64D via PCA for the bandit), and **native zero-shot image–text alignment** so life-stage prompts and caretaker-defined tags work without retraining from scratch.
- **Remember:** Tagging runs **once at photo upload** (cached in local SQLite), not on every swipe — so even ~200–350 ms per photo is imperceptible to the user.

### 2. High-Accuracy Reference / Runner-Up — **SigLIP-B/16** (and **CLIP-ViT-B/32** baseline)
- **Why:** Both sit around ~84–89 MB INT8 (heavy for an Android APK), but give us a strong accuracy ceiling in Week 2 when we measure **precision@5** on our 200–300 labelled Singapore/family test set.
- **Decision rule (Week 2):** Stick with **MobileCLIP-S1** if its precision@5 is within ~3–5% of SigLIP-B/16 (and beats the CLIP-ViT-B/32 zero-shot baseline once heads are trained).

### 3. Ultra-Lightweight Fallback — **MobileNetV3-Large**
- **Why:** Tiny footprint (~4.0 MB INT8) and ultra-fast on CPU (**21.8 ms/img**), **but vision-only** — it cannot score arbitrary text prompts (so life-stage and sensitive-topic tagging would require fully supervised heads).
- **Decision rule:** Keep as our backup only if MobileCLIP-S1 exceeds latency/memory limits on a mid-range Android phone during Sem 2 Week 6 on-device benchmarking.

---

## 3. Winter Week 2 Confirmation (Gate 3 Held-Out `local_test_set`, `N = 266`)

The Week 2 held-out benchmark ([winter-w2.md](../progress-tracker/winter-w2.md)) **confirmed `MobileCLIP-S1` as our locked primary encoder**:

| Encoder (`local_test_set`, `N = 266`) | Est. INT8 (MB) | Scene Top-1 (10 cov) | Scene Top-3 (all 13) | SG-Only Scene | Object mAP (9) | Combined `R-Precision@5` | Safety Recall / FPR |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CLIP-ViT-B/32** (ZS Baseline) | `83.8` | **`0.6134`** | `0.7857` | `0.6786` | `0.6059` | `0.7159` | `0.977 / 0.538` |
| **SigLIP-B/16** (ZS Ceiling) | `88.6` | `0.5773` | `0.8045` | `0.6429` | `0.6080` | `0.6310` | `0.884 / 0.283` |
| **MobileCLIP-S1** (Zero-Shot) | **`20.5`** | `0.6031` | **`0.8271`** | **`0.7143`** | **`0.6879`** | `0.7786` | `0.907 / 0.489` |
| **CV Model v1 (`MobileCLIP-S1` + Linear)** | **`~20.6`** | `0.4845`* | `0.6692`* | `0.7143` | `0.5985` | **`0.8502`** | `0.907 / 0.489` |

*\*Linear scene head trained only on Western Places365 overfit away from Singapore scenes (`0.836` in-domain val → `0.485` SG test); `MobileCLIP-S1` zero-shot outperformed both larger encoders on SG scenes and objects at **4× smaller size**.*

**Locked decisions going into Week 4:**
1. **Primary encoder:** **MobileCLIP-S1 (`datacompdr`)** — beats both `CLIP-ViT-B/32` and `SigLIP-B/16` on `R-Precision@5`, `Scene Top-3`, and `SG-Only Scene` at `~20.5 MB` INT8.
2. **Bandit feature handoff:** Exported via `MobileCLIP-S1` + `PCA-64` (`d = 97`); see [003 — CV-to-Bandit Feature Handoff](003-cv-to-bandit-handoff.md).
3. **Next (Week 4 with Rae):** Fix the 3 Gate 3 error slices (SG scene domain shift, safety filter `48.9%` FPR, and vintage B&W hallucinations) per [ml/cv/nextSteps.md](../../ml/cv/nextSteps.md); keep `reparameterize_model()` fusion and TFLite/ONNX export for Sem 2 Week 6.
