# 🧠 AI Resume–Job Matcher

*NLP · Semantic Similarity · Skill Extraction*

An **AI-powered resume analysis system** that extracts skills from resumes and job descriptions, computes **semantic similarity using transformer embeddings**, and produces **explainable match scores**.

This project demonstrates **real-world NLP + ML engineering**, including preprocessing, skill taxonomy design, vector similarity, and deployment considerations.

---

## 🚀 Features

* Resume & Job Description text analysis
* Skill extraction using curated taxonomy
* Semantic similarity using transformer embeddings
* Explainable match scores:

  * Skill Match Score
  * Semantic Similarity Score
  * Final Match Score
* Streamlit-based interactive UI
* Modular ML pipeline (preprocessing, extraction, matching)

---

## 🏗️ Architecture (Local Setup)

```
Streamlit UI (Frontend)
        ↓ HTTP
FastAPI Backend (Inference & Scoring)
        ↓
NLP + ML Pipeline
```

> Note: For free-tier cloud deployment, the backend can be consolidated into Streamlit.
> Locally, the project supports **separate backend + frontend execution**.

---

## 📁 Project Structure

```
.
├── api/
│   └── main.py              # FastAPI backend
├── src/
│   ├── preprocessing/
│   ├── extraction/
│   ├── matching/
│   └── utils/
├── ui/
│   └── app.py               # Streamlit frontend
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## ⚙️ Prerequisites

* Python **3.9 or 3.10**
* Git
* Windows / macOS / Linux

Check versions:

```bash
python --version
git --version
```

---

## 🧪 Run Locally (Step-by-Step)

### 1️⃣ Clone the repository

```bash
git clone https://github.com/NishiSharma01/ai-resume-job-matcher.git
cd ai-resume-job-matcher
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows (PowerShell):**

```powershell
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

You should see `(venv)` in the terminal.

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

> First install may take time due to `torch` and `sentence-transformers`.

---

## ▶️ Run Backend (FastAPI)

### ✅ Correct command (Windows-safe)

```powershell
python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

Expected output:

```
Uvicorn running on http://127.0.0.1:8000
```

Backend endpoint:

```
http://127.0.0.1:8000
```

---

## ▶️ Run Frontend (Streamlit)

Open a **new terminal** (keep backend running), then:

```powershell
python -m streamlit run ui/app.py
```

Streamlit will show:

```
Local URL: http://localhost:8501
```

Open that URL in your browser.

---

## 🧪 Sample Test Input

### Resume

```
Data Engineer with experience in Python, SQL, and ETL pipelines.
Worked with Pandas, NumPy, PySpark, Docker, and FastAPI.
Experience with AWS S3 and data processing workflows.
```

### Job Description

```
Looking for a Data Engineer with strong Python and SQL skills.
Experience with ETL pipelines, Pandas or PySpark is required.
Familiarity with APIs and cloud platforms is a plus.
```

Expected:

* High skill match
* High semantic similarity
* Clearly explained matched skills

---

## 🌐 Deployment

* **Hugging Face Spaces (CPU – Free Tier)**
* Docker-based deployment
* Streamlit used for UI + inference in cloud

🔗 **Live Demo:**
👉 [https://huggingface.co/spaces/sharmanishi01/ai-resume-job-matcher-demo](https://huggingface.co/spaces/sharmanishi01/ai-resume-job-matcher-demo)

---

## 🧠 Tech Stack

* Python
* FastAPI
* Streamlit
* NLTK
* Sentence-Transformers
* Scikit-learn
* Docker
* Hugging Face Spaces

---

## 📌 Current Status

✅ Skill extraction working
✅ Semantic similarity working
✅ Local backend + frontend setup
✅ Free cloud deployment

🔜 Future improvements:

* Skill gap recommendations
* Role-based weighting
* Resume section-wise scoring
* Authentication & persistence

---

## 👤 Author

**Nishi Sharma**
Aspiring ML / Data Engineer
Open to **internships and entry-level roles**

---

⭐ If you found this project useful, feel free to star the repo!

