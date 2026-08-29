"""
app.py
-------
Streamlit front-end for the Resume-Job Match Analyzer.
Run with:  streamlit run app.py
"""

import streamlit as st
from resume_parser import parse_uploaded_file
from analyzer import analyze

st.set_page_config(page_title="Resume-Job Match Analyzer", page_icon="🧩", layout="centered")

st.title("🧩 Resume–Job Match Analyzer")
st.write(
    "Upload your resume and paste a job description to see how well they match — "
    "including skill gaps and improvement suggestions."
)

# ---------- INPUT SECTION ----------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Resume")
    resume_file = st.file_uploader("Upload resume (PDF / DOCX / TXT)", type=["pdf", "docx", "txt"])

with col2:
    st.subheader("💼 Job Description")
    jd_input_method = st.radio("Provide JD via:", ["Paste text", "Upload file"], horizontal=True)
    if jd_input_method == "Paste text":
        jd_text_input = st.text_area("Paste the job description here", height=200)
        jd_file = None
    else:
        jd_file = st.file_uploader("Upload JD (PDF / DOCX / TXT)", type=["pdf", "docx", "txt"], key="jd_file")
        jd_text_input = None

analyze_btn = st.button("🔍 Analyze Match", type="primary", use_container_width=True)

# ---------- ANALYSIS ----------
if analyze_btn:
    if not resume_file:
        st.error("Please upload your resume.")
    elif jd_input_method == "Paste text" and not jd_text_input:
        st.error("Please paste the job description.")
    elif jd_input_method == "Upload file" and not jd_file:
        st.error("Please upload the job description file.")
    else:
        with st.spinner("Analyzing..."):
            resume_text = parse_uploaded_file(resume_file)
            jd_text = jd_text_input if jd_input_method == "Paste text" else parse_uploaded_file(jd_file)

            if not resume_text.strip() or not jd_text.strip():
                st.error("Could not extract text. Please check your files/input and try again.")
            else:
                result = analyze(resume_text, jd_text)

                st.divider()
                st.subheader("📊 Results")

                # Overall score - big headline number
                score = result["overall_score"]
                if score >= 75:
                    color = "🟢"
                elif score >= 50:
                    color = "🟡"
                else:
                    color = "🔴"
                st.metric("Overall Compatibility Score", f"{score}% {color}")
                st.progress(min(int(score), 100) / 100)

                # Sub-metrics
                m1, m2 = st.columns(2)
                m1.metric("Skill Match", f"{result['skill_match_pct']}%")
                m2.metric("Keyword Similarity", f"{result['keyword_similarity_pct']}%")

                st.divider()

                # Matched vs missing skills
                sk1, sk2 = st.columns(2)
                with sk1:
                    st.markdown("**✅ Matching Skills**")
                    if result["matched_skills"]:
                        for s in result["matched_skills"]:
                            st.write(f"- {s.title()}")
                    else:
                        st.write("None found.")

                with sk2:
                    st.markdown("**❌ Missing Skills**")
                    if result["missing_skills"]:
                        for s in result["missing_skills"]:
                            st.write(f"- {s.title()}")
                    else:
                        st.write("None — great coverage!")

                st.divider()

                # Suggestions
                st.markdown("**💡 Improvement Suggestions**")
                for suggestion in result["suggestions"]:
                    st.info(suggestion)

st.divider()
st.caption("Built with Python + Streamlit + scikit-learn (TF-IDF cosine similarity).")