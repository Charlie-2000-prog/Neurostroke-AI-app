# 🧠 NeuroStroke AI

**An explainable, decision-support prototype that triages brain-scan findings by urgency — built to show how AI could help stroke teams act faster, without ever replacing the clinician.**

Capstone project · M.S. in Health Care Technology · Clark University
Author: **Junior Charlie Maposa**

![Status](https://img.shields.io/badge/status-proof--of--concept-0e7490)
![Type](https://img.shields.io/badge/type-capstone-informational)
![Stack](https://img.shields.io/badge/stack-HTML%20%7C%20JS%20%7C%20Canvas-555)
![Not for clinical use](https://img.shields.io/badge/⚠️-not%20for%20clinical%20use-b45309)

---

### 🔗 Try it

| | |
|---|---|
| **▶ Live app** | [Open NeuroStroke AI](https://charlie-2000-prog.github.io/neurostroke/) |
| **📄 Full case study** | [Read the case study](https://charlie-2000-prog.github.io/case-study/) |
| **🎬 Demo video** | [Watch on YouTube](https://youtu.be/zH7e-lXzVHw) |

**Test account** — Username: `reviewer1` · Password: `NeuroStroke2026`

> You can also run it locally in seconds — see [Run it locally](#-run-it-locally) below.

---

## What it does

Stroke care is a race against the clock: every minute an ischemic stroke goes untreated, the brain loses roughly **1.9 million neurons**. The slowest link is often getting a scan read and prioritized. NeuroStroke AI targets that triage gap.

A signed-in reviewer uploads a brain image and, in seconds, sees:

- 🧠 **An automatically detected region of interest** — real segmentation on the actual pixels
- 📐 **Radiomics** — first-order, texture, and shape measurements
- ⚖️ **A transparent risk score** — an inspectable formula, not a black box
- 🔍 **An explanation** — the specific features that pushed the score up or down
- 📄 **A clinician-readable report**
- 📋 **A prioritized worklist** — cases ranked Immediate → Routine

---

## Screenshots

| Case prioritization | Analysis dashboard (with explainability) |
|---|---|
| ![Case prioritization](case-prioritization.png) | ![Analysis dashboard](dashboard.png) |

| Model performance (simulated) | System architecture |
|---|---|
| ![Model performance](model-performance.png) | ![System architecture](architecture.png) |

---

## How it works

Every uploaded image flows through the same six-stage pipeline. The analysis stages run **genuinely** on your pixels; the scoring stage is a deliberately **transparent, inspectable formula**.

```
1 · Load  →  2 · Segment  →  3 · Radiomics  →  4 · Score  →  5 · Explain  →  6 · Report + prioritize
  image      Otsu + regions   stats·texture·shape  formula      top features     clinician report
```

---

## Tech stack

| Layer | Technology |
|---|---|
| **Front end** | HTML5, CSS3 and vanilla JavaScript in one self-contained file: no framework, no build step, no third-party code |
| **Image analysis** | HTML Canvas 2D API; Otsu thresholding, skull stripping, connected-component region detection, first-order statistics, GLCM texture and shape metrics |
| **Scoring & explainability** | Transparent weighted formula ("Heuristic scoring v1"), feature-contribution explanations for every score, urgency tiers from Immediate to Routine |
| **Onboarding & accessibility** | Narrated guided tour using the Web Speech API, with WebVTT captions and a full transcript |
| **Security & privacy** | SHA-256-hashed demo credentials; images and cases stay in the viewer's own browser; no server, no tracking |
| **Hosting & testing** | GitHub Pages and Vercel (static, $0); automated pipeline and end-to-end tests in headless Chrome |
| **Planned back end** | Python, FastAPI, SQLAlchemy, PostgreSQL, DICOM support, per-user case ownership and audit logging |
| **ML roadmap** | A model trained with scikit-learn or PyTorch on licensed, de-identified scans; PyRadiomics features; SHAP explanations |

---

## ✅ Testing & results

The analysis pipeline was tested on 9 synthetic images: six brain "phantoms" with a planted lesion (dark/ischemic-like or bright/hemorrhagic-like, varying size, contrast, noise and resolution from 64 to 2,048 px), one with no lesion, and two invalid inputs (a blank image and random noise). Each ran through the same `analyzeUploadedImage` function the app uses.

| Check | Result |
|---|---|
| Images analyzed without a crash or script error | **9 / 9** |
| Planted lesions detected | **6 / 6** |
| Lesion type correct (ischemic-like vs hemorrhagic-like) | **6 / 6** |
| Lesion images flagged Urgent | **5 / 6** (the smallest lesion was rated Routine) |
| No-lesion image scored "No acute finding" | Yes |
| Blank image rejected with guidance | Yes |
| Random-noise image rejected | **No** (it was scored "No acute finding") |
| Analysis time per image | 6–72 ms |

End-to-end browser tests (sign-in, landing page, navigation, the nine-step guided tour, phone and desktop layouts) all passed with no script errors.

These are synthetic test images: the results show the pipeline behaves as designed, **not** clinical accuracy. Rerun them yourself with the scripts in [`tests/`](tests/).

---

## 💻 Run it locally

This repo ships as a single self-contained `index.html` — no build step, no dependencies.

**Option A — just open it**
Download the repo and double-click `index.html`.

**Option B — serve it (recommended for full feature support)**
```bash
git clone https://github.com/Charlie-2000-prog/Neurostroke-AI-app.git
cd Neurostroke-AI-app
python3 -m http.server 8000
# then open http://localhost:8000
```

Sign in with the test account above, or create your own on the "Create account" tab.

---

## 🛡️ Responsible AI

- **Transparency over black boxes** — every score ships with the measurements that produced it.
- **Privacy by design** — all image analysis runs on-device in the browser; no upload, no backend, no patient data in transit.
- **No overclaiming** — demo data is synthetic and clearly labeled; performance metrics are tagged "simulated."
- **Decision support, not diagnosis** — framed throughout as a human-in-the-loop tool.
- **Standards followed** — NIST AI Risk Management Framework 1.0, WHO guidance on AI for health, and HIPAA de-identification for any real data. Under the FDA's Clinical Decision Support guidance, software that analyzes medical images is a medical device, so a clinical version would need FDA review.

> ⚠️ **NeuroStroke AI is an academic proof-of-concept. It is not a medical device, is not clinically validated, and must not be used for real diagnosis or treatment decisions.**

---

## 🗺️ Roadmap

- **v1.1** — reject non-brain images and route small findings to urgent review, closing the two gaps found in testing
- **v2** — FastAPI backend with persistent, per-user storage and real DICOM support
- **v3** — a trained, validated model on a licensed, de-identified dataset, with SHAP explanations
- **v4** — PACS integration, audit logging, and a path toward regulatory review

---

## 👤 Author

**Junior Charlie Maposa** — M.S. Health Care Technology, Clark University.
Targeting AI/Machine Learning Specialist, Clinical Data Analyst, and Health Care Technology Manager roles.

- [LinkedIn](https://www.linkedin.com/in/junior-charlie-maposa-ba5652210)
- [Portfolio](https://charlie-2000-prog.github.io/) (also on [Vercel](https://charlie-2000-proggithubio.vercel.app/))

## 🙏 Acknowledgments

- Faculty advisor: Prof. Jas Gaurav Singh, Clark University
- Fonts: IBM Plex Sans & IBM Plex Mono (Google Fonts, SIL Open Font License)
- AI assistance: Claude, ChatGPT and Cursor (see the AI-use disclosure in the [case study](https://charlie-2000-prog.github.io/case-study/))

## 📄 License

Released under the [MIT License](LICENSE).
