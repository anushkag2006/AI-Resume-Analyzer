import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv() # This loads the .env file

# Correct way to configure using the .env file
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel('gemini-1.5-pro')

def get_gemini_summary(resume_text, jd_text):
    prompt = f"Compare the following resume and job description. Provide a summary of strengths and weaknesses:\n\nResume:\n{resume_text[:2000]}\n\nJD:\n{jd_text[:2000]}"
    response = model.generate_content(prompt)
    return response.text