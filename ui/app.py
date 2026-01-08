import sys
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

import streamlit as st
from src.utils.file_loader import extract_text
import streamlit.components.v1 as components


import requests

def backend_alive():
    try:
        health_url = API_URL.replace("/match", "/health")
        response = requests.get(health_url, timeout=2)
        return response.status_code == 200
    except:
        return False


st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f172a, #020617);
        color: #e5e7eb;
    }

    h1, h2, h3 {
        color: #38bdf8;
    }

    div[data-testid="metric-container"] {
        background-color: #020617;
        border: 1px solid #1e293b;
        padding: 15px;
        border-radius: 12px;
        box-shadow: 0 0 10px rgba(56,189,248,0.15);
    }

    textarea {
        background-color: #020617 !important;
        color: #e5e7eb !important;
        border-radius: 8px;
    }

    button[kind="primary"] {
        background: linear-gradient(90deg, #38bdf8, #6366f1);
        border-radius: 10px;
        color: black;
        font-weight: bold;
    }

    .stAlert {
        background-color: #020617;
        border-left: 4px solid #38bdf8;
        color: #e5e7eb;
    }

    /* ⬇️ PASTE YOUR CODE RIGHT HERE ⬇️ */

    .matched-box {
        background: linear-gradient(135deg, #020617, #020617);
        border: 1px solid #38bdf8;
        border-radius: 14px;
        padding: 20px;
        margin-top: 20px;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.25);
    }

    .skill-category {
        color: #22d3ee;
        font-weight: 600;
    }

    .skill-values {
        color: #e5e7eb;
    }

    </style>
    """,
    unsafe_allow_html=True
)




API_URL = "http://127.0.0.1:8000/match"




# Page config
st.set_page_config(
    page_title="AI Resume–Job Matcher",
    layout="wide"
)

st.title("🧠 AI Resume–Job Match Analyzer")
if not backend_alive():
    st.warning("⚠️ Backend is waking up. Please wait a few seconds and try again.")
else:
    st.success("✅ Backend is ready")

st.markdown(
    """
    <p style="font-size:18px; color:#cbd5f5;">
    Upload or paste your resume and job description to get an
    <b>explainable AI-based match score</b> powered by NLP & skill taxonomy.
    </p>
    """,
    unsafe_allow_html=True
)



# Input section
st.markdown("## 📄 Input Documents")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Resume Content")

    resume_file = st.file_uploader(
        "Upload Resume (PDF or DOCX)",
        type=["pdf", "docx"]
    )

    resume_text = st.text_area(
        "Or paste resume text",
        height=250
    )

    if resume_file:
        try:
            resume_text = extract_text(resume_file)
            st.success("Resume text extracted successfully. You can edit it if needed.")
        except Exception as e:
            st.error(f"Failed to read file: {e}")


with col2:
    st.subheader("Job Description")
    jd_text = st.text_area("Paste Job Description", height=250)

analyze = st.button("Analyze Match")

if analyze and resume_text and jd_text:
    with st.spinner("Analyzing via AI API..."):
        payload = {
            "resume_text": resume_text,
            "job_description": jd_text
        }

        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            result = response.json()
        else:
            st.error("Failed to get response from API")
            st.stop()


    st.divider()

    # Results
    st.subheader("📊 Match Results")
    st.caption("Scores combine skill overlap and semantic similarity")


    col3, col4, col5 = st.columns(3)
    st.metric("Final Match Score", f"{result['final_score']}%")
    st.metric("Skill Match", f"{result['skill_match_score']}%")
    st.metric("Semantic Match", f"{result['semantic_similarity_score']}%")

    st.divider()

    # Skills section
    st.subheader("🛠 Skills Analysis")


    col6, col7 = st.columns(2)

    with col6:
        st.markdown("### Resume Skills (Detected)")

        resume_skills = result.get("resume_skills", {})

        if not resume_skills or all(len(v) == 0 for v in resume_skills.values()):
            st.info("No relevant skills detected in the resume.")
        else:
            html = """
            <div style="
                border: 1px solid #22c55e;
                border-radius: 14px;
                padding: 18px;
                margin-top: 8px;
                background-color: #020617;
                box-shadow: 0 0 12px rgba(34, 197, 94, 0.25);
            ">
            """

            for category, skills in resume_skills.items():
                if skills:
                    html += f"""
                    <p style="margin:6px 0;">
                        <span style="color:#4ade80; font-weight:600;">
                            {category}
                        </span>
                        <span style="color:#e5e7eb;">
                            : {', '.join(skills)}
                        </span>
                    </p>
                    """

            html += "</div>"

            components.html(html, height=220, scrolling=True)



    with col7:
        st.markdown("### Job Skills (Detected from JD)")

        job_skills = result.get("job_skills", {})

        if not job_skills or all(len(v) == 0 for v in job_skills.values()):
            st.info("No relevant skills detected in the job description.")
        else:
            html = """
            <div style="
                border: 1px solid #f59e0b;
                border-radius: 14px;
                padding: 18px;
                margin-top: 8px;
                background-color: #020617;
                box-shadow: 0 0 12px rgba(245, 158, 11, 0.25);
            ">
            """

            for category, skills in job_skills.items():
                if skills:
                    html += f"""
                    <p style="margin:6px 0;">
                        <span style="color:#fbbf24; font-weight:600;">
                            {category}
                        </span>
                        <span style="color:#e5e7eb;">
                            : {', '.join(skills)}
                        </span>
                    </p>
                    """

            html += "</div>"

            components.html(html, height=220, scrolling=True)

    

    st.markdown("### 🔗 Matched Skills (Resume ↔ Job)")

    matched_skills = result.get("matched_skills", {})

    if not matched_skills:
        st.info("No overlapping skills found between the resume and job description.")
    else:
        html = """
        <div style="
            border: 1px solid #38bdf8;
            border-radius: 14px;
            padding: 20px;
            margin-top: 10px;
            background-color: #020617;
            box-shadow: 0 0 15px rgba(56, 189, 248, 0.25);
            font-family: sans-serif;
        ">
        """

        for category, skills in matched_skills.items():
            html += f"""
            <p style="margin: 8px 0;">
                <span style="color:#22d3ee; font-weight:600;">
                    {category}
                </span>
                <span style="color:#e5e7eb;">
                    : {', '.join(skills)}
                </span>
            </p>
            """

        html += "</div>"

        components.html(html, height=180, scrolling=False)




        





