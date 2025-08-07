import streamlit as st
from backend import extract_text, match_score, get_justification
import tempfile

st.title("AI-Powered Resume Screener")

st.write("Upload a resume (PDF) and paste a job description below to get a match score and a recruiter-style justification.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"], key="resume")
job_description = st.text_area("Paste Job Description", height=200)

if st.button("Evaluate Candidate"):
    if not uploaded_file or not job_description.strip():
        st.error("Please upload a PDF resume and paste the job description.")
    else:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            resume_text = extract_text(tmp_file.name)
        
        with st.spinner("Scoring..."):
            score = match_score(resume_text, job_description)
            percent = round(100 * score)
            st.metric(label="Match Score", value=f"{percent}%")
            justification = get_justification(resume_text, job_description)
            st.write("**Recruiter's Justification:**")
            st.info(justification)
