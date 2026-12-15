# Tech Stack & ML Architecture

> Source: [Team 30 DAP Project Proposal](https://docs.google.com/document/d/1pa0SmWUyksGX9nxXc63Oqnyg0jnxz2oABCV1V4ZMKj0/edit)

**4.5 Proposed Tech Stack** 


| Area | Layer | Choice | Reason |
| :---: | :---: | :---: | :---: |
| App | App framework | Flutter (Dart), Android first; iOS if time allows | One codebase; iOS builds need a Mac and an Apple developer account |
| App | Media | Flutter image widgets, video\_player; frame extraction for video tagging (package to be confirmed) | Content stays in app storage |
| App | Access control | PIN or biometric via local\_auth | Separates caretaker mode from the feed |
| On-device backend | Service layer | Dart services the UI calls instead of a web API: tagging, recommendation, logging and reports | Replaces the prototype’s cloud API routes, so no data leaves the phone |
| On-device backend | Background processing | Dart isolates for tagging and bandit updates | Heavy work runs without freezing the feed |
| On-device backend | Local database | SQLite via drift, encrypted with SQLCipher | Stores interaction logs, tags, embeddings and the caretaker profile |
| On-device backend | Reports | In-app caretaker view; PDF export via the pdf package | No server needed |
| ML environment | Training platform | Google Colab (GPU runtime) for all ML work | Free GPUs; shared notebooks for the whole team |
| ML environment | Storage | Google Drive mounted in Colab for datasets, cached embeddings and checkpoints | Colab sessions reset, so data and models must persist outside them |
| Computer vision | Image encoder | Pretrained MobileCLIP (candidates: a small SigLIP model, a MobileNet baseline) via OpenCLIP | One shared encoder produces embeddings for all tag heads and the bandit |
| Computer vision | Tag heads | Small PyTorch linear or MLP heads for scene, object, era and life stage | Fast to train; tiny overhead on the phone |
| Computer vision | Model export | PyTorch to TFLite (LiteRT) via AI Edge Torch, with ONNX as a fallback route; quantised | Shrinks the model for mid-range phones |
| Computer vision | On-device inference | tflite\_flutter | Runs the encoder and heads on the phone |
| Reinforcement learning | Training and offline evaluation | Python, NumPy, scikit-learn (PCA); simulator and KuaiRec replay | Fast iteration before porting |
| Reinforcement learning | On-device bandit | Contextual bandit written in Dart, on 32–64-dimension features | Small matrix updates run after each session |
| Tooling | Data handling | FiftyOne (Open Images subsets) and pandas in Colab | Downloads only the classes we need |
| Tooling | Experiment tracking | Google Colab | Keeps metrics across Colab sessions and team members; only metrics are logged, no user data |
| Tooling | Development server (optional) | FastAPI on a laptop, reached over local Wi-Fi | Lets the app test new Python models before export; not part of the final app |
| Tooling | Collaboration | GitHub, with notebooks saved to the repo | Separate folders for the app and the ML code |



**5. Machine Learning Techniques Required**

**Note:** *You do not need to be overly technical at this stage. If you are unsure of the exact model or algorithm, describe the type of analysis or capability you think may be needed (e.g., regression, classification, clustering, recommendation, NLP, computer vision, time-series forecasting, geospatial analysis).*

**Computer vision:** a single on-device image encoder produces one embedding per photo, and small heads on top of it predict each tag type: scene (trained on a Places365 subset), objects and concepts (linear probe on Open Images labels), era (classification or regression trained on Date Estimation in the Wild) and life stage (zero-shot text prompts, checked against our labelled set). **We use a pretrained encoder rather than training one from scratch, and select it by comparing lightweight candidates (e.g. MobileCLIP, a small SigLIP model and a MobileNet baseline) on quality, size and speed on a mid-range phone.** Zero-shot CLIP tagging is the baseline. For video, keyframes are sampled at about 1 per second and their embeddings averaged. The heads are trained offline in PyTorch, and the full model is exported to TFLite or ONNX and quantised to run on mid-range phones through Flutter.

**Recommendation:** a contextual bandit (linear Thompson sampling, compared with LinUCB) that learns each user's preferences over photo features, so that reactions to one photo carry over to similar ones and newly uploaded photos can be ranked immediately. **Rather than the full embedding, the bandit uses a compact feature vector for each photo: its tag scores plus the embedding reduced to 32–64 dimensions with PCA, learned offline. This keeps each update to a small matrix operation that runs quickly on the phone, and we compare feature sizes to find the best trade-off between accuracy and speed.** The caretaker profile sets the starting preferences. The reward is built from implicit feedback (likes, replays, caretaker-noted positive reactions, minus quick exits and flags). The bandit updates on the phone after each session. It is evaluated offline by replay on KuaiRec, with a synthetic user simulator, **and on real interaction logs from 20–30 consenting users.**

**Reporting:** SQL aggregation over the local interaction logs, turned into plain-language summaries and suggested conversation topics with templates.

**Evaluation metrics:**

- **Tagging:** precision@k for object and life-stage tags; top-k accuracy for scenes; mean absolute error in years for era.
- **Recommendation:** positive-response rate, cumulative regret and sessions-to-adapt, compared with random and popularity baselines; **for simulated users, similarity between the learned and true preference vectors.**
- **Deployment:** model size, inference time per image, and memory use on a mid-range phone.
- **Reports:** caretaker ratings of usefulness.
