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
| **▶ Live app** | [Open NeuroStroke AI](https://claude.ai/artifact/Gj88AxARVvSM9SFMN5Hh1K) |
| **📄 Full case study** | [Read the case study](https://claude.ai/artifact/MYgeZS4mr8YCGtokmbzSWD) |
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
| ![Case prioritization](<img width="1500" height="1079" alt="case-prioritization" src="https://github.com/user-attachments/assets/572eadea-02f1-4a3f-bb25-b3d8c5dcd059" />
 | ![Dashboard](<img width="1500" height="3652" alt="dashboard" src="https://github.com/user-attachments/assets/3bab080e-69e7-4b93-acfe-e3347a759cdf" />
 |

| Model performance (simulated) | System architecture |
|---|---|
| ![Performance](<img width="1500" height="1161" alt="model-performance" src="https://github.com/user-attachments/assets/d6658f07-f8a3-4357-9fab-4121daa5e716" />
 | ![Architecture]( <img width="1500" height="3925" alt="architecture" src="https://github.com/user-attachments/assets/1464d174-af73-4e7e-b572-5f801aa0bc1a" />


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
| **Front end** | React / TypeScript architecture, component-driven UI, custom charts _(this repo ships a self-contained build)_ |
| **Image analysis** | HTML Canvas + JavaScript — Otsu thresholding, connected-component ROI, first-order statistics, GLCM texture, shape metrics |
| **Planned back end** | Python, FastAPI, SQLAlchemy, SQLite (per-user case ownership) |
| **AI / imaging (roadmap)** | scikit-learn, NumPy, pandas; optional PyRadiomics, OpenCV, PyTorch, SHAP |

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

> ⚠️ **NeuroStroke AI is an academic proof-of-concept. It is not a medical device, is not clinically validated, and must not be used for real diagnosis or treatment decisions.**

---

## 🗺️ Roadmap

- **v2** — FastAPI backend with persistent, per-user storage and real DICOM support
- **v3** — a trained, validated model on a licensed, de-identified dataset, with SHAP explanations
- **v4** — PACS integration, audit logging, and a path toward regulatory review

---

## 👤 Author

**Junior Charlie Maposa** — M.S. Health Care Technology, Clark University.
Targeting AI/Machine Learning Specialist, Clinical Data Analyst, and Health Care Technology Manager roles.

- [LinkedIn](https://www.linkedin.com/in/junior-charlie-maposa-ba5652210)
- [Portfolio](https://charlie-2000-proggithubio.vercel.app/)

## 🙏 Acknowledgments

- Faculty advisor: Prof. Jas Gaurav Singh, Clark University
- Fonts: Inter & Fraunces (Google Fonts, OFL)
- AI assistance: Claude, ChatGPT, Cursor, etc.
## 📄 License

Released under the [MIT License](LICENSE).
