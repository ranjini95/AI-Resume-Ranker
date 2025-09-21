import streamlit as st
import pandas as pd
from utils.resume_parser import extract_resume_text
from utils.jd_parser import get_jd_text
from utils.ranking import rank_resumes
import os
from datetime import datetime

# ---------- Page Config ----------
st.set_page_config(
    page_title="AI Resume Ranker",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- Top Bar ----------
# ---------- Top Bar ----------
col1, col2, col3 = st.columns([1, 4, 2])

with col1:
    st.image("logo.png", width=120)  # Logo on the left

with col2:
    st.markdown(
        "<h1 style='margin:0; color:black;'>AI Resume Ranking System</h1>",
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div style='text-align:right; font-size:14px;'>
            👨‍💻 Ranjini | ✉️ <a href='mailto:ranjinikrishnan11@gmail.com'>ranjinikrishnan11@gmail.com</a> &nbsp; ⋮
        </div>
        """,
        unsafe_allow_html=True
    )


st.markdown("<hr>", unsafe_allow_html=True)

# ---------- Job Description Input ----------
st.subheader("Paste Job Description")
jd_input = st.text_area("Job Description", height=200)

# ---------- Resume Upload ----------
st.subheader("Upload Resumes (PDF / DOCX)")
resume_files = st.file_uploader(
    "Upload your resumes", type=["pdf", "docx"], accept_multiple_files=True
)

# ---------- Enter / Submit Button ----------
if st.button("📥 Enter / Rank Resumes"):
    if not jd_input:
        st.warning("Please paste a Job Description above.")
    elif not resume_files:
        st.warning("Please upload one or more resumes above.")
    else:
        st.subheader("Ranking Results")

        # Extract resume texts
        resume_texts = []
        resume_names = []

        with st.spinner("Processing resumes..."):
            for file in resume_files:
                if file.type in ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"]:
                    resume_texts.append(extract_resume_text(file))
                    resume_names.append(file.name)
                else:
                    st.warning(f"{file.name} is not a supported file type and was skipped.")

            # Job description text
            jd_text = get_jd_text(jd_input)

            # Rank resumes
            scores = rank_resumes(resume_texts, jd_text)

        # Results dataframe
        results_df = pd.DataFrame({
            "Resume": resume_names,
            "Match Score (%)": (scores * 100).round(2)
        }).sort_values(by="Match Score (%)", ascending=False)

        # ---------- Results & Visualization ----------
        st.dataframe(results_df, use_container_width=True)

        st.subheader("Visual Match Scores")
        st.bar_chart(results_df.set_index("Resume")["Match Score (%)"])

        st.subheader("Resume Previews")
        for name, text in zip(resume_names, resume_texts):
            with st.expander(name):
                st.write(text[:500] + "...")

        # ---------- Download & Save ----------
        st.download_button(
            label="📥 Download Results (CSV)",
            data=results_df.to_csv(index=False).encode("utf-8"),
            file_name="resume_ranking_results.csv",
            mime="text/csv"
        )

        if st.button("💾 Save Results to Server"):
            os.makedirs("data/results", exist_ok=True)
            filename = f"data/results/ranked_resumes_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv"
            results_df.to_csv(filename, index=False)
            st.success(f"Results saved as {filename}")
