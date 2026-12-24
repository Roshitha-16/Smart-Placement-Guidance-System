import streamlit as st
from resume_parser import extract_text
from job_matcher import match_resume

st.set_page_config(
    page_title="Smart Placement Guidance System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Smart Placement Guidance System")

st.write(
    "Analyze your resume, identify skill gaps "
    "and improve your career readiness."
)

resume = st.file_uploader(
    "Upload your resume",
    type=["pdf", "docx"]
)

job_description = st.text_area(
    "Enter Job Description",
    height=200
)

if st.button("Analyze Resume", type="primary"):

    if resume and job_description.strip():

        resume_text = extract_text(resume)

        if not resume_text.strip():
            st.error("No readable resume text found.")
            st.stop()

        result = match_resume(
            resume_text,
            job_description
        )

        if result["score"] is None:
            st.warning(
                "No recognized skills found in "
                "the job description."
            )
            st.stop()

        st.success("Analysis Completed!")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Skill Match Score",
            f'{result["score"]}%'
        )

        col2.metric(
            "Matched Skills",
            len(result["matched"])
        )

        col3.metric(
            "Missing Skills",
            len(result["missing"])
        )

        st.progress(result["score"] / 100)

        st.subheader("Matched Skills")

        for skill in result["matched"]:
            st.write(f"✅ {skill}")

        st.subheader("Missing Skills")

        for skill in result["missing"]:
            st.write(f"❌ {skill}")

        st.subheader("Learning Recommendations")

        for skill in result["missing"]:
            st.info(
                f"Learn {skill} and build "
                "a practical project."
            )

        if not result["missing"]:
            st.success(
                "All recognized required skills matched."
            )

    else:
        st.warning(
            "Please upload a resume and "
            "enter a job description."
        )