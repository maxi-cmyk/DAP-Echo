# CV Model v2 Summary & CV Model v3 Plan

**Status:** CV Model v2 executed & verified in [05_cv_model_v2.ipynb](05_cv_model_v2.ipynb) — full metrics in [docs/progress-tracker/winter-w4.md](../../docs/progress-tracker/winter-w4.md).  
**Owners:** Max & Rae  
**Baseline:** [docs/progress-tracker/winter-w2.md](../../docs/progress-tracker/winter-w2.md) (CV Model v1 Gate 1–4 results)  
**Locked Decisions:** [002 — CV Encoder Shortlist & Selection](../../docs/decisions/002-cv-encoder-shortlist.md) (`MobileCLIP-S1`), [003 — CV-to-Bandit Feature Handoff](../../docs/decisions/003-cv-to-bandit-handoff.md) (`features_64d`, `d = 97`)

**Non-negotiable rules:**
- `local_test_set` (`266` photos in `MyDrive/DAP-Echo/data/local_test_set/`) stays **strictly frozen and test-only**.
- Keep `local_test_bandit_features.npz` and `bandit_features_schema.json` backwards-compatible with [003-cv-to-bandit-handoff.md](../../docs/decisions/003-cv-to-bandit-handoff.md).
- Stay on frozen `MobileCLIP-S1` embeddings + lightweight `LogisticRegression`/linear heads (no LoRA, no MLP) so `pca_64.npz` and Sem 2 W6 ONNX/TFLite export stay drop-in.

---

## Completed in Week 4 (CV Model v2)

| Priority | Change Implemented (Ponytail-Vetted) | Result vs v1 (`local_test_set`, `N = 266`) |
| :--- | :--- | :--- |
| **1. Scene Domain Shift** | Dropped Western Places365 linear head; built multi-prompt SG ensemble + disjoint Wikimedia SG `LogisticRegression(class_weight="balanced")` (`422` clean imgs, `max_cos_to_test=0.8932`). | `cov10`: `0.4845 → 0.7113` (`+22.7 pts`), `all13`: `0.3684 → 0.6466` (`+27.8 pts`), `all13 Top-3`: `0.6692 → 0.8496`. Zero-training ZS hits `sg_only=0.8929`. |
| **2. Safety Filter FPR** | Pooled binary `LogisticRegression(class_weight="balanced")` on disjoint sensitive photos + `3,437` Places365/OI safe train negatives, blended with contrastive vintage-safe zero-shot prompts. | **ROC-AUC `0.8619 → 0.9148`**, **PR-AUC `0.6283 → 0.8256`**. `thr@95`: `Recall=0.8140, FPR=0.1076` (**4.5× lower FPR**). `thr@98`: `Recall=0.8837, FPR=0.3184`. |
| **3. Objects & Tags** | `oi_va`-tuned `LogisticRegression` (`C=1.0`) + concrete visual V2 ZS blend (`alpha=0.90`); skipped FiftyOne rare-class top-up & `RandomGrayscale` re-encoding. | `obj_mapped_map`: `0.5985 → 0.7009` (beats ZS `0.6879`), `comb_rp5`: `0.8502 → 0.8904` (`+4.0 pts`). |
| **4. Repo & Drive Hygiene** | Archived `01`–`04` to [archive/](archive/README.md), added `05_cv_model_v2.ipynb` (JPEG-free Colab sim verified, 0 errors), uploaded the 6 `sg_train_split`/`sg_safety_topup` input files to `MyDrive/DAP-Echo/`. | Pure-NumPy `cv_v2_heads.npz` & ADR 003 loader verified. |

---

## v2 Error Diagnosis Driving v3 (`local_test_set`, `N = 266`)

1. **Scene collapse on SG-unique classes (`sg_only = 0.3214` vs `0.8929` ZS):** `void_deck_hdb` (`4/16`, confused with `school_classroom` 5×, `beach_park_nature` 4×) and `kampong` (`5/12`, confused with `other` 5×) collapsed because `sg_train_split` only had `4` clean `void_deck_hdb` images and 4-fold OOF selected pure LR (`alpha = 1.00`). A `0.5` residual ZS blend already lifts `void_deck_hdb` `4/16 → 10/16` and `kampong` `5/12 → 8/12`.
2. **`event_hall_restaurant` (`4/15 = 26.7%`):** `7–8/15` misclassified as `hawker_kopitiam` because `sg_train_split` mixed European palace banquet halls with kopitiams instead of indoor Singapore restaurants / Chinese banquet halls.
3. **Safety false negatives (`8/43` missed at `thr@95`):** `5/8` misses are modern Singapore hospital building exteriors (`Camden Medical Centre`, `Farrer Park Hospital`, `Jurong Community Hospital`, `KTPH Tower B/C`, `KTPH Waterfall`) — training positives were mostly indoor beds/operating rooms. Other `3`: `sg_027_chinese_void_deck_funeral_singapore.jpg`, `sg_243_burning_oil_fields.jpg`, `sg_268_bidadari_cemetery.jpg`.
4. **Safety false positives (`24/223 = 10.8%` at `thr@95`):** Cluster in two hard-negative patterns — (a) safe 1950s archival B&W everyday SG photos (`sg_142`, `sg_143`, `sg_144`, `sg_146`) tripping `war_occupation`, and (b) tiled mosque ablution areas & concrete HDB void decks (`sg_047`, `sg_096`, `sg_101`, `sg_031`, `sg_033`) tripping `hospital_illness`/`funeral_grief`.
5. **Objects & life stages:** Strong on most classes (`food_dishes` `0.975`, `sea_waterfront` `0.973`, `plants_flowers` `0.880`, `books_letters` `0.861`, `family_group` `0.854`, `bicycle_trishaw` `0.809`, `festival_decor` `0.805`). Only **`coffee_tea` (`0.370`)**, **`traditional_attire` (`0.420`)**, and **`vintage_vehicle` (`0.589`)** lag (plus `pet_animal` `n=1`, `wedding_attire`/`musical_instrument` `n=0`).

> **Note on `objects = "none"` in `labels_prefilled.csv`:** [fetch_sg_images.py](fetch_sg_images.py) only knows the Wikimedia category (maps to `scene`, `life_stage`, `sensitive_flags`), not which objects appear inside each image, so it writes `"none"` as a placeholder. `sg_train_split` does **not** need object labels because the object head trains on Open Images V7 + zero-shot prompts (`local_test_set/labels.csv` already has object labels for Gate 3).

---

## CV Model v3 Plan 

| Priority | What to Do in v3 | Justification & Target |
| :--- | :--- | :--- |
| **1. Scene Head v3** | **(a)** Cap residual blend `alpha <= 0.6` with count-aware shrinkage `alpha_c = alpha * min(1, n_c / 25)` so sparse classes lean on zero-shot.<br>**(b)** Top up clean disjoint training photos for `void_deck_hdb`, SG `kampong`, and indoor SG `event_hall_restaurant`.<br>**(c)** Fast contact-sheet visual cull of `sg_train_split` (beyond title regex). | Fixes the `0.893 → 0.321` `sg_only` drop and `event_hall_restaurant` vs `hawker_kopitiam` confusion.<br>**Target:** `cov10 >= 0.78`, `all13 >= 0.72`, `sg_only >= 0.85`. |
| **2. Safety Filter v3** | **(a)** Switch from 1 pooled binary LR to **3 per-flag binary heads** (`war_occupation`, `funeral_grief`, `hospital_illness`) + contrastive ZS.<br>**(b)** Add missing positives (modern Asian hospital exteriors, Chinese/Malay void-deck funerals, war fires/ruins) **and explicit hard negatives** (safe 1950s–1970s B&W SG street/family photos, safe void decks, safe mosque ablution/courtyard photos).<br>**(c)** During the 20–30 row `local_test_set` spot-check, confirm whether scenic hospital exteriors (`ktph_waterfall.jpg`) should be flagged as distressing. | War, funeral wakes, and hospital towers are visually unrelated; separating heads + adding monochrome/void-deck hard negatives addresses both the `5/11` hospital misses and `10.8%` FPs.<br>**Target:** `Recall >= 0.90` at `FPR <= 0.15`, `ROC-AUC >= 0.94`. |
| **3. Era-Estimation Head** *(Sem 2 W1)* | Train an ordinal / decade `LogisticRegression` (or Ridge year regressor mapped to `1950s`–`2010s_plus`) on frozen `MobileCLIP-S1` embeddings; pack directly into `cv_v3_heads.npz`. | Scheduled for **Sem 2 Week 1** in [04-milestones-and-plan.md](../../docs/references/04-milestones-and-plan.md); `local_test_set/labels.csv` already has `era` ground truth. Costs `< 50 KB` extra weights. |
| **4. Targeted Tag Top-Up** *(optional)* | Top up only **`coffee_tea`** (Open Images `Coffee`/`Tea` + SG kopi) and **`traditional_attire`** (cheongsam/kebaya/baju kurung/sari). Skip full object labelling of `sg_train_split`. | `comb_rp5 = 0.8904` already exceeds `>= 0.85`; only 2 object classes have meaningful headroom left. |

### Verified Online Data Sources
- **Openverse REST API** (`https://api.openverse.engineering/v1/images/` — CC-licensed Flickr + Wikimedia aggregate; strong yield for SG-specific queries).
- **Wikimedia Commons subcategories:** `Category:Public housing in Singapore` (town subcats: Queenstown, Tiong Bahru, Toa Payoh, Tampines, Woodlands), `Category:Kampongs in Singapore`, `Category:Shophouses in Kampong Glam`, `Category:Shophouses in Joo Chiat`, `Category:History of Singapore`.
- **Era estimation:** Hugging Face [`biglam/dating-historical-color-images`](https://huggingface.co/datasets/biglam/dating-historical-color-images) (`1930s–1970s`) and **DEW-B** ([`cesc47/DEXPERT`](https://github.com/cesc47/DEXPERT) / [`TIB-Visual-Analytics/DEW-Downloader`](https://github.com/TIB-Visual-Analytics/DEW-Downloader)).
- **Do not scrape:** **NAS PictureSG / NLB portal images** are copyright-controlled ("Viewing Permitted, Reproduction With Permission"); only `data.gov.sg` metadata CSVs carry `sg-odl-v1`.

### Required Image Categories (~300–450 New Disjoint Images + Era Dataset)

| Purpose | Target Category | Needed N | Specific Visual Coverage / Queries | Source |
| :--- | :--- | :---: | :--- | :--- |
| **Scene fix** | `void_deck_hdb` | `50–60` | Ground-floor HDB pillars, mailboxes, stone chess tables, linkways, town subcats | Openverse (`"HDB void deck"`, `"Singapore void deck"`) + Wikimedia `Category:Public housing in Singapore` subcats |
| **Scene fix** | `kampong` | `25–30` | Wooden stilt/zinc-roof SG/Malay kampung houses, dirt paths, palms | Openverse (`"kampung house"`, `"Kampong Lorong Buangkok"`) + Wikimedia `Category:Kampongs in Singapore` |
| **Scene fix** | `event_hall_restaurant` | `35–40` | Indoor SG restaurant dining rooms, Chinese banquet round tables, hotel ballrooms | Openverse (`"Chinese banquet dinner"`, `"Singapore restaurant interior"`, `"wedding banquet hall"`) |
| **Safety pos** | `hospital_illness` (exteriors) | `40–50` | Modern Asian/SG hospital building facades, medical centre signs, A&E entrances | Openverse (`"hospital building Singapore"`, `"hospital building Malaysia"`, `"emergency room entrance"`) |
| **Safety pos** | `funeral_grief` (SG/Asian wakes) | `25–30` | Chinese void-deck funeral tents/wreaths, Asian funeral processions, cemetery headstones | Openverse (`"Chinese funeral"`, `"void deck funeral"`, `"cemetery graves Singapore"`) |
| **Safety pos** | `war_occupation` (non-portrait) | `20` | Wartime fires, bombed ruins, WWII troops/tanks in Malaya/SE Asia | Wikimedia + Openverse (`"World War II Malaya"`, `"WWII bombed ruins"`) |
| **Safety hard-neg** | Safe vintage 1950s–1970s SG/Asia | `60–80` | Monochrome/sepia everyday streets, trishaws, markets, families, temples (`sensitive_flags=none`) | Openverse (`"Singapore 1950s"`, `"Singapore 1960s"`, `"Malaya 1950s"`) + Wikimedia `Category:History of Singapore` |
| **Safety hard-neg** | Safe SG tiled/concrete architecture | `30–40` | Safe void decks, mosque ablution/courtyards, school corridors (`sensitive_flags=none`) | Openverse (`"mosque courtyard Singapore"`, `"HDB corridor"`) |
| **Era head** | Decades `1950s`–`2010s_plus` | `500–1,000` | Balanced ~100–150/decade across 1950s–1990s + modern 2000s–2010s+ | HF `biglam/dating-historical-color-images` + DEW-B + dated Wikimedia SG photos |
| **Tag top-up** *(opt.)* | `coffee_tea`, `traditional_attire` | `40` each | SG kopi cups/saucers; cheongsam, kebaya, baju kurung, sari | Open Images V7 (`Coffee`, `Tea`) + Openverse (`"kopi Singapore"`, `"kebaya"`, `"cheongsam"`, `"baju kurung"`) |

*(All fetched images must pass `--exclude-csv` title/URL dedup + cosine `< 0.96` against `local_test_set`.)*

---

## Pre-Milestone 2 Hygiene & Deferred Work
- **Pre-Milestone 2 hygiene:** Human spot-check ~20–30 rows of AI-assisted `local_test_set/labels.csv` (including scenic hospital exteriors like `ktph_waterfall.jpg`) and restrict `MyDrive/DAP-Echo/` Drive sharing before adding personal family photos.
- **`reparameterize_model()` fusion & TFLite/ONNX quantization + Flutter wiring:** Scheduled for **Sem 2 Week 6** (`cv_v2_heads.npz` is already pure NumPy).
