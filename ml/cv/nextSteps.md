# CV Model v2 — Winter Week 4 Fine-Tuning Plan

**Owners:** Max & Rae (starting Dec 26–28)  
**Baseline:** [docs/progress-tracker/winter-w2.md](../../docs/progress-tracker/winter-w2.md) (CV Model v1 Gate 1–4 results)  
**Locked Decisions:** [002 — CV Encoder Shortlist & Selection](../../docs/decisions/002-cv-encoder-shortlist.md) (`MobileCLIP-S1`), [003 — CV-to-Bandit Feature Handoff](../../docs/decisions/003-cv-to-bandit-handoff.md) (`features_64d`, `d = 97`)

**Non-negotiable rules:**
- `local_test_set` (`266` photos in `MyDrive/DAP-Echo/data/local_test_set/`) stays **strictly frozen and test-only** — every v2 experiment is scored on the exact same Gate 3 metrics so Milestone 1 → Milestone 2 gains stay leak-free.
- Keep `local_test_bandit_features.npz` and `bandit_features_schema.json` backwards-compatible with [003-cv-to-bandit-handoff.md](../../docs/decisions/003-cv-to-bandit-handoff.md) so Coen swaps the file with zero code changes.

---

## Priority 1 — Fix Western-to-SG Scene Domain Shift (`0.603` ZS → `0.485` Linear)

- **Why:** Places365 linear scene head gained `+7.3 pts` in-domain (`0.763 → 0.836`) but dropped `-11.9 pts` on Singapore photos (`0.603 → 0.485`), misclassifying mosque ablution areas, hawker centres, and shophouses.
- **Step 1a (Zero-cost quick win, ~30 min):**
  - Build a **multi-prompt Singapore ensemble** (`5–8` curated templates per scene, e.g. `"a photo of a Singapore HDB void deck"`, `"a hawker centre food stall in Singapore"`).
  - Test a **residual zero-shot blend** (`logits = α * linear_z + (1 - α) * zs_z`, tuning `α` on a validation fold) instead of replacing zero-shot outright.
  - **Pass target:** Beat `CLIP-ViT-B/32` (`0.613`) and `MobileCLIP-S1` ZS (`0.603`) on `scene_cov10_top1`, and push all-13 Top-1 `> 0.60`.
- **Step 1b (Disjoint SG training split — Max & Rae):**
  - Assemble a **strictly disjoint `300–500` image Singapore training split** (assert `0` filename/URL/pHash overlap with `local_test_set`) covering SG scenes (`hawker_kopitiam`, `void_deck_hdb`, `kampong`, `wet_market`, `street_shophouse`, `temple_place_of_worship`) plus `1950s–1970s` archival scenes.
  - Train a **residual linear or 2-layer MLP adapter** on frozen `MobileCLIP-S1` embeddings first; only try **last-block LoRA** if the adapter plateaus below target.
  - **Pass target:** All-13 Scene Top-1 `>= 0.70`, SG-only (`void_deck_hdb`, `kampong`) `>= 0.80`.

---

## Priority 2 — Cut Safety Filter False-Positive Rate (`48.9%` → `<= 15%`)

- **Why:** Zero-shot `MobileCLIP-S1` hits `90.7%` recall on `sensitive_flags` (`war_occupation`, `funeral_grief`, `hospital_illness`), but flags `48.9%` of safe photos.
- **What:**
  - First test **contrastive safe-vs-sensitive prompt scoring** (`score(sensitive) - score(safe_anchor)`) and sweep per-flag thresholds on a disjoint validation slice.
  - If FPR remains `> 15%` at `90%` recall, train a tiny **3-class / binary linear safety head** on frozen `MobileCLIP-S1` embeddings using disjoint Wikimedia/Open Images training examples of wartime, hospitals, funerals, and everyday scenes.
- **Pass target:** **`Recall >= 90%`** with **`FPR <= 15%`** on `local_test_set`.

---

## Priority 3 — Fix Vintage B&W Hallucinations & Rare-Object mAP

- **Why:** `8` of the worst `20` errors in `v1_worst20_errors.csv` were `1940s–1950s` B&W/sepia photos where monochrome aesthetics triggered false `family_group`/`childhood` tags; meanwhile `Object Macro mAP` (`0.599`) trailed `MobileCLIP-S1` ZS (`0.688`).
- **What:**
  - Add **grayscale augmentation** (`RandomGrayscale(p=0.2)`) when caching training embeddings for linear/MLP heads so monochrome photos stop collapsing onto `family_group`/`childhood`.
  - Flip `TOP_UP_RARE_OPEN_IMAGES = True` (pulling `books_letters`, `sea_waterfront`, `bicycle_trishaw`, `musical_instrument`, `coffee_tea`) and re-evaluate in `05_finetune_v2.ipynb`.
- **Pass target:** Beat `MobileCLIP-S1` ZS `Object Macro mAP` (`> 0.688`) while keeping calibrated `R-Precision@5 >= 0.85`.

---

## Explicitly Deferred Beyond Week 4 (YAGNI)

- **Era-estimation head (`Date Estimation in the Wild`):** Scheduled for **Sem 2 Week 1**.
- **`reparameterize_model()` fusion & TFLite/ONNX quantization + Flutter wiring:** Scheduled for **Sem 2 Week 6**.
- **Pre-Milestone 2 hygiene:** Human spot-check ~20–30 rows of the AI-assisted `local_test_set/labels.csv` (and optionally add a few `wedding_attire` / `musical_instrument` photos) before locking final Milestone 2 tables.
