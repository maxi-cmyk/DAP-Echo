# 003 — CV-to-Bandit Feature Handoff Contract

**Status:** Active (v1 exported; interface frozen for Week 3–4)  
**Owners:** Max (CV) → Coen (Recommender / Contextual Bandit)  
**Date:** 2026-12-16  
**Source Notebook:** [ml/cv/archive/04_train_heads_v1.ipynb](../../ml/cv/archive/04_train_heads_v1.ipynb) *(v2 drop-in exported by [ml/cv/05_cv_model_v2.ipynb](../../ml/cv/05_cv_model_v2.ipynb))*  
**Results Context:** [docs/progress-tracker/winter-w2.md](../progress-tracker/winter-w2.md) (Gate 4)

---

## 1. Decision

Freeze a single, self-contained feature handoff contract between the CV pipeline and the contextual bandit (LinUCB / Linear Thompson Sampling) so Coen can run Week 3 simulator benchmarks and Week 4 bandit selection independently while Max & Rae fine-tune CV v2:

1. **Default feature vector:** **`features_64d` (`d = 97`)** = `[PCA-64 (64), scene_probs_10 (10), tag_scores_23_z (23)]`.
2. **Why `64D` over `32D`:** On the held-out Singapore `local_test_set` (`N = 266`), `pca_64.npz` retains **`59.8%` explained variance** and **`ρ = 0.847`** pairwise cosine-similarity rank correlation vs. full `512D` embeddings, compared to `44.5%` / `ρ = 0.803` for `pca_32.npz`. A `97 × 97` bandit covariance matrix (`~38 KB` float32) still updates in `< 1 ms` in Dart on-device. Keep `features_32d` (`d = 65`) as a 1-line ablation in Week 3.
3. **Hard safety pre-filter (not a bandit feature):** `sensitive_flags` (`war_occupation`, `funeral_grief`, `hospital_illness`) are **excluded from the bandit feature vector** and applied as a hard caretaker blocklist *before* candidate ranking, so the bandit never explores a distressing photo just to learn negative reward.
4. **Version stability:** When CV v2 ships in Week 4, the `.npz` keys and `bandit_features_schema.json` structure stay identical — Coen swaps the file with zero code changes.

---

## 2. Exported Artifacts in Google Drive

All files are in **`MyDrive/DAP-Echo/checkpoints/`** (plus ground-truth labels for simulator personas in **`MyDrive/DAP-Echo/data/local_test_set/`**):

| File | Contents / Shape | Purpose |
| :--- | :--- | :--- |
| `checkpoints/local_test_bandit_features.npz` | `filenames (266,)`, `features_32d (266, 65)`, `features_64d (266, 97)` (`float32`, finite) | Ready-to-load item feature matrix for Simulator v1 & Week 3 bandit runs |
| `checkpoints/bandit_features_schema.json` | Exact class lists, feature slice order, and validation calibration stats | Maps every feature index to its human-readable scene / object / life-stage tag |
| `checkpoints/pca_64.npz` & `pca_32.npz` | `mean (512,)`, `components (k, 512)`, `explained_variance_ratio (k,)` | Leak-free PCA projection matrices fit strictly on Places365 + Open Images train (`n = 3,437`) |
| `data/local_test_set/labels.csv` | `266` rows with `scene`, `objects`, `era`, `life_stage`, `sensitive_flags`, `conversation_prompt` | Ground-truth attributes for synthetic user personas & safety pre-filtering |

### Feature Slice Layout (`features_64d`, `d = 97`)

| Slice | Dim | Source | Value Range / Scale |
| :--- | :---: | :--- | :--- |
| `x[:, 0:64]` | `64` | `PCA-64` on L2-normalized `MobileCLIP-S1` `512D` embedding | Unbounded, typical std `~0.05–0.15` |
| `x[:, 64:74]` | `10` | `scene_probs_10` (softmax over 10 Places365-mapped Echo scenes) | `[0, 1]`, sums to `1.0` |
| `x[:, 74:97]` | `23` | `tag_scores_23_z` (15 objects + 8 life-stage tags, val z-scored) | Roughly `[-3, +3]`, std `~1.0` |

*(For `features_32d`, `d = 65`, slices are `0:32`, `32:42`, `42:65`.)*

---

## 3. Implementation Notes for Coen (Important)

1. **Normalize feature blocks before `A += x xᵀ`:** Because `PCA-64` coordinates have small magnitudes (`~0.1`) while `tag_scores_23_z` has std `~1.0`, raw concatenation lets the 23 tag dimensions dominate the covariance matrix and drown out visual similarity. L2-normalize each of the 3 blocks (or standardize each column and unit-normalize `x`) before feeding `x` into LinUCB / Thompson Sampling.
2. **Known v1 caveat on `scene_probs_10`:** Gate 3 showed the Places365 linear scene head overfit to Western scenes (`0.485` Top-1 on SG photos vs. `0.603` zero-shot), whereas `tag_scores_23_z` (`R-Precision@5 = 0.850`) and `PCA-64` (`ρ = 0.847`) are strong. Week 4 CV v2 will upgrade the scene block in-place without changing the schema.
3. **Minimal Python loader snippet:**

```python
import json
import numpy as np
import pandas as pd

CKPT = "/content/drive/MyDrive/DAP-Echo/checkpoints"
DATA = "/content/drive/MyDrive/DAP-Echo/data/local_test_set"

npz = np.load(f"{CKPT}/local_test_bandit_features.npz", allow_pickle=True)
schema = json.load(open(f"{CKPT}/bandit_features_schema.json"))
labels = pd.read_csv(f"{DATA}/labels.csv").set_index("filename").loc[npz["filenames"]]

X = npz["features_64d"].astype(np.float32)  # (266, 97)

# Recommended: L2-normalize each block before linear bandit updates
def norm_block(B):
    return B / np.maximum(np.linalg.norm(B, axis=1, keepdims=True), 1e-8)

X_bandit = np.concatenate([norm_block(X[:, :64]), norm_block(X[:, 64:74]), norm_block(X[:, 74:])], axis=1)
X_bandit = norm_block(X_bandit)  # unit-norm feature vector per photo

# Hard safety pre-filter example (caretaker blocks war_occupation & hospital_illness)
blocked = {"war_occupation", "hospital_illness"}
safe_mask = ~labels["sensitive_flags"].apply(lambda s: bool(set(str(s).split("|")) & blocked)).to_numpy()
```

---

## 4. Open Items to Confirm in Week 3
- [ ] **Coen:** Confirm `features_64d` (`d = 97`) vs. `features_32d` (`d = 65`) regret & runtime in Simulator v1.
- [ ] **Coen & Shan He:** Mirror `bandit_features_schema.json` into the Week 4 local SQLite schema design.
