# 📄 AI Resume Analyzer

An intelligent, ATS-friendly web application built with Streamlit that uses Natural Language Processing (NLP) to help job seekers optimize their resumes. 

Upload your resume, paste the Job Description, and instantly get a comprehensive ATS score, identified missing skills, and actionable suggestions to get past automated screening bots.

## ✨ Features

- **Exact PDF Rendering:** Displays the original uploaded resume side-by-side with the analysis (via base64 embedding).
- **Smart Skill Matching:** Automatically extracts and highlights Matched vs. Missing skills based on the Job Description.
- **Advanced ATS Scoring:** Uses TF-IDF and Cosine Similarity to calculate an accurate ATS match score.
- **Actionable Feedback:** Provides targeted suggestions for specific missing keywords (e.g., PyTorch, TensorFlow).
- **Professional UI:** Features a modern dark-theme dual-panel dashboard with custom CSS, loading spinners, and easy re-upload functionality.
- **Format Support:** Seamlessly handles PDF and DOCX file uploads.

## 🛠️ Tech Stack

- **Frontend:** Streamlit (Python), Custom CSS
- **Backend:** Python
- **NLP & Machine Learning:** Scikit-learn (TF-IDF, Cosine Similarity), Difflib
- **Data Handling:** Pandas, NumPy
- **File Parsing:** PyPDF2/pdfplumber (PDF), python-docx (DOCX)

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/AI-Resume-Analyzer.git
   cd AI-Resume-Analyzer
