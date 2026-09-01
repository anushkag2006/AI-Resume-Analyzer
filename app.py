import streamlit as st
import base64
from pdf_parser import extract_text_from_pdf
from docx_parser import extract_text_from_docx
from extraction import extract_skills
from semantic_matcher import get_similarity_score
from ATS_style import generate_feedback
import os
from dotenv import load_dotenv
load_dotenv() # This loads the .env file

API_KEY = os.getenv("GEMINI_API_KEY")
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.markdown("""
<style>
    .stApp {
        font-family: 'Poppins', sans-serif;
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    }
    .block-container { padding-top: 2rem; padding-bottom: 2rem; }
    .score-card {
        background-color: rgba(255, 255, 255, 0.05);
        padding: 20px; border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        margin-bottom: 20px;
    }
    .ats-score {
        font-size: 72px; font-weight: 800; color: #00ffcc;
        text-align: center; line-height: 1; margin-bottom: 10px;
    }
    .stButton > button {
        width: 100%; background: linear-gradient(90deg, #00c6ff, #0072ff);
        color: white; border: none; border-radius: 8px;
        height: 50px; font-weight: 600; font-size: 16px;
    }
    .stButton > button:hover { box-shadow: 0 4px 15px rgba(0, 198, 255, 0.4); }
</style>
""", unsafe_allow_html=True)

if "analyzed" not in st.session_state:
    st.session_state.analyzed = False
    st.session_state.match_score = 0
    st.session_state.feedback = {}
    st.session_state.resume_text = ""
    st.session_state.uploaded_file = None

st.title("📄 AI Resume Analyzer")

if not st.session_state.analyzed:
    uploaded_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])
    jd_text = st.text_area("Paste Job Description here", height=200)

    if st.button("Analyze"):
        if uploaded_file is None or not jd_text:
            st.error("Please provide a job description.")
        else:
            with st.spinner("Analyzing your resume against the job description..."):
                if uploaded_file.type == "application/pdf":
                    resume_text = extract_text_from_pdf(uploaded_file.getvalue())
                else:
                    resume_text = extract_text_from_docx(uploaded_file.getvalue())
                
                resume_skills = extract_skills(resume_text)
                jd_skills = extract_skills(jd_text)
                match_score = get_similarity_score(resume_text, jd_text) * 100
                feedback = generate_feedback(resume_text, jd_text, resume_skills, jd_skills)
                
                st.session_state.match_score = match_score
                st.session_state.feedback = feedback
                st.session_state.resume_text = resume_text
                st.session_state.uploaded_file = uploaded_file
                st.session_state.analyzed = True
                st.rerun()

else:
    st.button("🔄 Re-upload / New Analysis", on_click=lambda: st.session_state.update(analyzed=False))
    st.markdown("---")
    
    col_score, col_resume = st.columns([1, 1.5])

    with col_score:
        st.markdown("### 📊 ATS Analysis")
        
        # Score Card
        st.markdown(f"""
        <div class="score-card">
            <h3 style="text-align:center; margin:0;">ATS Score</h3>
            <div class="ats-score">{st.session_state.match_score:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)
        
        # ---------------------------------------------------------
        # NEW: 3-COLUMN GRID FOR SKILLS AND SUGGESTIONS
        # ---------------------------------------------------------
        st.markdown("### 🔍 Skill Analysis")
        
        matched = st.session_state.feedback.get("matched_skills", [])
        missing = st.session_state.feedback.get("missing_skills", [])
        suggestions = st.session_state.feedback.get("suggestions", [])
        
        # Create 3 distinct columns
        col_match, col_missing, col_sugg = st.columns(3)
        
        with col_match:
            st.markdown("#### ✅ Matched")
            if matched:
                for skill in matched:
                    st.markdown(f"- {skill}")
            else:
                st.info("None")
                
        with col_missing:
            st.markdown("#### ❌ Missing")
            if missing:
                for skill in missing:
                    st.error(f"- {skill}")  # Using error styling to make it pop
            else:
                st.success("None")
                
        with col_sugg:
            st.markdown("#### 💡 Suggestions")
            if suggestions:
                for suggestion in suggestions:
                    st.markdown(f"- {suggestion}")
            else:
                st.success("Great match!")

    with col_resume:
        st.markdown("### 📄 Uploaded Resume")
        if st.session_state.uploaded_file is not None:
            if st.session_state.uploaded_file.type == "application/pdf":
                base64_pdf = base64.b64encode(st.session_state.uploaded_file.getvalue()).decode('utf-8')
                pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="700" style="border-radius: 8px; border: 1px solid #ccc; background-color: #fff;"></iframe>'
                st.markdown(pdf_display, unsafe_allow_html=True)
            else:
                st.markdown(f'<div style="background-color: #fff; padding: 20px; border-radius: 8px; color: #333;">{st.session_state.resume_text}</div>', unsafe_allow_html=True)