# Playtest & Distribution Options (For Week 3 Confirmation)

**Owner:** Max (Week 1 draft) → Shan He & team (Week 3 decision)  
**Context:** Echo is a privacy-first Flutter app targeting Android first (iOS optional). In Sem 2 Weeks 8–10, we plan usability sessions with caretakers and older adults (target: 5+ testers, plus internal team playtesting from Winter Week 3 onward).

---

## 1. Platform Decision (Week 3)

| Dimension | Option A: Android-only (Recommended) | Option B: Android + iOS |
| :--- | :--- | :--- |
| **Build requirements** | Works on macOS, Windows, and Linux with Android Studio. | Requires macOS + full Xcode + Apple Developer Program (US\$99/yr for TestFlight). |
| **On-device ML (`tflite_flutter`)** | Single delegate path (CPU/XNNPACK + NNAPI/GPU delegate); predictable APK size & benchmarks. | Needs separate CoreML/Metal verification and Xcode signing maintenance. |
| **Tester coverage** | Covers Android phones/tablets; we can bring 1–2 dedicated test Android devices to in-person usability sessions. | Covers testers who insist on using their own iPhone/iPad. |
| **Recommendation** | **Go Android-first** through Milestone 3; only add iOS after Milestone 3 if we have spare bandwidth and a paid Apple Developer account. | — |

---

## 2. Internal Dev & Testing Target (Week 3)

| Target | Pros | Cons | Best Used For |
| :--- | :--- | :--- | :--- |
| **Android Emulator** | Zero hardware needed; instant reset; easy to test multiple screen sizes (phone + tablet). | Does not reflect real mobile CPU/RAM/thermal latency for TFLite inference. | Day-to-day UI/UX development (Shan He) and logic/SQLite integration (Coen, Rae). |
| **Physical Android Phone (USB / Wireless ADB)** | Real touch ergonomics (critical for older adults), real camera/gallery access, accurate inference latency & memory benchmarks. | Requires a physical Android device per developer or shared test phone. | All CV/bandit latency benchmarks (Max) and UX ergonomics checks. |

**Recommendation:** Use **Android Emulator** for fast UI/UX iteration and a **physical mid-range Android phone** as the ground-truth target for all Milestone 3 latency benchmarks and usability testing.

---

## 3. Distribution Options for Playtesting (Team & External Testers)

| Option | Setup Effort | Cost | Tester Friction | Privacy / Offline Fit | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Direct APK Sideload (GitHub Releases / Google Drive / USB)** | Very low (`flutter build apk --release`) | Free | Medium — testers must enable *"Install unknown apps"* once. | **Best** — zero third-party SDKs, no Play Store review, 100% local. | Ideal for internal team playtesting (Winter W3–Sem 2 W7) and in-person moderated sessions on our own test device. |
| **2. Dedicated Loaner Device(s) for Moderated Sessions** | Very low (pre-install APK via ADB) | Free (using team's Android phone/tablet) | **Lowest** — tester just uses the device; no installs or permissions hassle. | **Best** — easy to wipe local SQLite DB between sessions. | Strongly recommended for older adults / caretakers in Sem 2 W8–W9 usability sessions. |
| **3. Firebase App Distribution** | Medium (Firebase project + CLI/GitHub Actions) | Free | Low-medium — tester installs Firebase App Tester app and accepts email invite. | Good — only used for APK delivery, not app telemetry/inference. | Useful if we want easy over-the-air updates to 5–20 remote Android testers without Play Store review. |
| **4. Google Play Internal Testing** | High (Play Console account, signing key, privacy policy, data safety form) | US\$25 one-time | Low — installs via Play Store link (up to 100 testers). | Good, though requires a Play Store privacy policy page. | Overkill for Winter/early Sem 2; only worth it if we run an unmoderated 20–30 user study on testers' personal phones. |
| **5. iOS TestFlight (only if iOS added)** | High (Apple Developer account, Xcode signing, App Store Connect) | US\$99/yr | Low — installs via TestFlight app. | Good. | Only pursue if iOS is confirmed in Week 3+. |

---

## 4. Recommended Plan for Week 3 Sign-Off

1. **Platform:** Commit to **Android-only** through Milestone 3 (re-evaluate iOS as a post-Milestone 3 stretch goal).
2. **Dev workflow:** **Emulator** for UI/feature dev + **physical Android phone** for on-device ML benchmarks.
3. **Internal team playtesting (Winter W3 – Sem 2 W7):** **Direct release APK** attached to GitHub Releases (or installed via ADB).
4. **External usability sessions (Sem 2 W8 – W9):**
   - Primary: **Pre-installed on a team Android phone/tablet** for moderated sessions (zero install friction, easy data wipe).
   - Optional (for consenting remote testers on their own Android phones): **Direct APK** or **Firebase App Distribution** (decide by Sem 2 Week 6 based on tester count).

---

## Open Questions for Week 3 Review (Shan He, Coen, Rae)

- [ ] Does everyone on the team have access to an Android emulator (and who has a physical Android phone for testing)?
- [ ] Are we aligned on **Android-only** through Milestone 3?
- [ ] For the 20–30 consenting users mentioned in Section 5 (real interaction logs), will those be collected via a **loaner device**, **direct APK**, or **Firebase App Distribution**?
