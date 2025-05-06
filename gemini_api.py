import os
import google.generativeai as genai

# Set your Gemini 1.5 Flash API Key

genai.configure(api_key="AIzaSyBzMG730F9Q2Ohapk5QpPUAJlQ8ArVRbsQ")

# Initialize Gemini 1.5 Flash model (FREE)
model = genai.GenerativeModel('models/gemini-1.5-flash')

def get_resume_feedback(resume_text, job_desc):
    prompt = f"""You are a professional HR recruiter. Analyze the following resume text and compare it with the job description. 
    Provide specific feedback on strengths, weaknesses, missing keywords, and improvement tips. 
    Resume Text: {resume_text}
    Job Description: {job_desc}
    Give feedback in bullet points.
    """
    response = model.generate_content(prompt)
    return response.text