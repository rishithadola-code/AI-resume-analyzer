
import streamlit as st
from resume_parser import extract_resume_text
from analyzer import extract_skills, compare_skills

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------------------------
# CUSTOM CSS - CLEAR TEXT & DESIGN
# ---------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F4F6FB;
    color: #172033;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Headings */
h1, h2, h3, h4 {
    color: #172554 !important;
    font-weight: 800 !important;
}

/* Normal paragraph and markdown text */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #263247 !important;
    font-size: 16px;
}

/* Labels */
label,
[data-testid="stWidgetLabel"] p {
    color: #172033 !important;
    font-weight: 600 !important;
}

/* Text area */
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border: 1px solid #AAB4C5 !important;
    border-radius: 10px !important;
    font-size: 15px !important;
}

/* Text area placeholder */
.stTextArea textarea::placeholder {
    color: #667085 !important;
    opacity: 1 !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    padding: 15px;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 22px;
    border: 1px solid #D9E0EB;
    border-radius: 14px;
}

/* Metric labels */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #475569 !important;
    font-weight: 700 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #172554 !important;
    font-weight: 800 !important;
}

/* Buttons */
.stButton > button {
    background-color: #5145CD !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px;
    font-weight: 700 !important;
    font-size: 16px !important;
}

/* Button hover */
.stButton > button:hover {
    background-color: #3730A3 !important;
    color: #FFFFFF !important;
}

/* Expander */
[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #D9E0EB;
    border-radius: 10px;
}

/* Expander heading */
[data-testid="stExpander"] summary {
    color: #172554 !important;
    font-weight: 700 !important;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #D6DCE8 !important;
}

/* Caption */
[data-testid="stCaptionContainer"] {
    color: #526078 !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# APPLICATION HEADING
# ---------------------------------

st.title("📄 AI Resume Analyzer")

st.markdown(
    "### Analyze your resume. Improve your career opportunities."
)

st.write(
    "Upload your resume and compare it with a job description "
    "to discover your matching and missing skills."
)

st.divider()


# ---------------------------------
# RESUME UPLOAD
# ---------------------------------

st.subheader("📁 Upload Your Resume")

resume = st.file_uploader(
    "Choose your resume in PDF format",
    type=["pdf"]
)

if resume is not None:

    st.success("Resume uploaded successfully!")

    resume_text = extract_resume_text(resume)

    if not resume_text.strip():

        st.error(
            "No readable text found. "
            "Please upload a text-based PDF."
        )

    else:

        skills = extract_skills(resume_text)

        st.divider()

        # Resume analysis
        st.subheader("🧠 Resume Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Resume Status",
                "Uploaded"
            )

        with col2:
            st.metric(
                "Skills Detected",
                len(skills)
            )

        st.markdown("### Your Technical Skills")

        if skills:
            st.success(" | ".join(skills))
        else:
            st.warning(
                "No predefined technical skills detected."
            )

        # Extracted resume text
        with st.expander("📃 View Extracted Resume Text"):

            st.text_area(
                "Resume Content",
                resume_text,
                height=220
            )

        st.divider()

        # ---------------------------------
        # JOB DESCRIPTION
        # ---------------------------------

        st.subheader("💼 Job Description")

        job_description = st.text_area(
            "Paste the job description here",
            height=180,
            placeholder=(
                "Example: We are looking for a Python Developer "
                "with Python, SQL, Machine Learning, Flask and Git."
            )
        )

        # ---------------------------------
        # ANALYZE BUTTON
        # ---------------------------------

        if st.button(
            "🚀 Analyze Job Match",
            use_container_width=True
        ):

            if not job_description.strip():

                st.warning(
                    "Please enter a job description first."
                )

            else:

                job_skills = extract_skills(job_description)

                if not job_skills:

                    st.warning(
                        "No recognized technical skills found "
                        "in the job description."
                    )

                else:

                    matched, missing, score = compare_skills(
                        skills,
                        job_skills
                    )

                    st.divider()

                    # ---------------------------------
                    # RESULTS DASHBOARD
                    # ---------------------------------

                    st.header("📊 Job Match Results")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "Match Percentage",
                            f"{score:.2f}%"
                        )

                    with col2:
                        st.metric(
                            "Matched Skills",
                            len(matched)
                        )

                    with col3:
                        st.metric(
                            "Missing Skills",
                            len(missing)
                        )

                    # Progress bar
                    st.markdown("### Resume Match Score")

                    st.progress(
                        min(max(score / 100, 0.0), 1.0)
                    )

                    if score >= 75:

                        st.success(
                            "Excellent match! Your resume covers "
                            "most of the required skills."
                        )

                    elif score >= 40:

                        st.info(
                            "Moderate match. You can improve "
                            "your resume further."
                        )

                    else:

                        st.warning(
                            "Low match. Consider developing "
                            "the missing skills."
                        )

                    st.divider()

                    # ---------------------------------
                    # MATCHED SKILLS
                    # ---------------------------------

                    st.subheader("✅ Matched Skills")

                    if matched:

                        st.success(
                            " | ".join(matched)
                        )

                    else:

                        st.write(
                            "No matching skills found."
                        )

                    # ---------------------------------
                    # MISSING SKILLS
                    # ---------------------------------

                    st.subheader("❌ Missing Skills")

                    if missing:

                        st.error(
                            " | ".join(missing)
                        )

                    else:

                        st.success(
                            "You have all the detected "
                            "required skills!"
                        )

                    st.divider()

                    # ---------------------------------
                    # IMPROVEMENT SUGGESTIONS
                    # ---------------------------------

                    st.subheader(
                        "💡 Resume Improvement Suggestions"
                    )

                    if missing:

                        for skill in missing:

                            st.write(
                                f"• Consider learning and "
                                f"practicing **{skill}**."
                            )

                    else:

                        st.write(
                            "Your resume covers all the recognized "
                            "skills in this job description."
                        )

                    st.info(
                        "Tip: Add relevant projects and practical "
                        "experience to demonstrate your skills."
                    )

else:

    st.info(
        "Please upload a PDF resume to get started."
    )


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "AI Resume Analyzer | Built with Python and Streamlit"
)
