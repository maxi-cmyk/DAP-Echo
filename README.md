# Echo (DAP)

**Echo** is a privacy-first, on-device personalised reminiscence feed for people with dementia. All computer vision tagging, contextual bandit recommendation, interaction logging, and caretaker reporting run locally on the phone with no cloud inference.

## Repository Structure

```text
DAP-Echo/
├── app/                        # Flutter mobile app (Android-first, iOS optional)
├── ml/
│   ├── Team30_EDA.ipynb        # Initial pre-programme EDA (CV + Recommender)
│   ├── cv/                     # Encoder benchmarks, data pipelines, labelling kit, tagger heads
│   └── recommender/            # Contextual bandits (Thompson sampling, LinUCB), simulator, KuaiRec replay
└── docs/
    ├── progress-tracker/       # Weekly progress logs (1 file/week, split by track)
    ├── decisions/              # Numbered architectural decisions (ADRs)
    └── references/             # Split sections of the approved DAP project proposal
```

## Team Tracks

- **Computer Vision:** Max & Rae (encoder selection, scene/object/era/life-stage heads, local test set)
- **Reinforcement Learning (Recommender):** Coen & Shan He (contextual bandit, reward shaping, simulator, offline replay)
- **Platform & Deployment:** Max (Flutter setup, model quantisation/export, on-device benchmarks)
- **UI/UX & Backend Integration:** Shan He (UI/UX lead), Rae & Coen (local SQLite/Dart service integration)

## Getting Started (Flutter App — Windows & macOS)

Everything machine-specific (`local.properties`, `gradlew`/`gradlew.bat`, `.dart_tool/`, `build/`) is gitignored and regenerated automatically by Flutter when you run the commands below.

### Prerequisites
1. Install the [Flutter SDK](https://docs.flutter.dev/get-started/install) (3.50+ stable) and add it to your `PATH`.
2. Install [Android Studio](https://developer.android.com/studio) and complete the **Standard** first-launch setup wizard (installs the Android SDK and an emulator).
3. In Android Studio: **Settings → Languages & Frameworks → Android SDK → SDK Tools** → check **Android SDK Command-line Tools (latest)** and click **Apply**.
4. Accept Android licenses and verify your setup:
   ```bash
   flutter doctor --android-licenses
   flutter doctor
   ```

### Clone & Run
```bash
git clone https://github.com/maxi-cmyk/DAP-Echo.git
cd DAP-Echo/app
flutter pub get
flutter devices      # verify an Android emulator or USB-debugging phone is listed
flutter run
```

> **Windows tip:** If you don't have a physical Android phone plugged in, launch an emulator first from Android Studio (**Device Manager**) or via `flutter emulators` → `flutter emulators --launch <emulator_id>`.

## Privacy & Data Hygiene

- **Never commit** personal photos, local test-set images, or large datasets/checkpoints to Git.
- Store datasets, cached embeddings, and model checkpoints in the shared team Google Drive (mounted in Google Colab).
