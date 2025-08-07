import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer, util
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.environ.get("PERPLEXITY_API_KEY"),
                base_url="https://api.perplexity.ai")

# 1. Extract Text from PDF
def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# 2. Get Semantic Match Score
_model = None
def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

def match_score(resume_text, jd_text):
    model = get_model()
    emb_resume = model.encode(resume_text, convert_to_tensor=True)
    emb_jd = model.encode(jd_text, convert_to_tensor=True)
    score = float(util.pytorch_cos_sim(emb_resume, emb_jd)[0][0])
    return score

# 3. LLM-based Justification
def get_justification(resume_text, jd_text):
    prompt = f"""You are an expert recruiter. Given this resume text and this job description, explain in one short paragraph why this candidate is a good or bad fit, focusing on their skills and experience.
Resume: {resume_text}
Job Description: {jd_text}
"""
    response = client.chat.completions.create(model="sonar-pro",  # Or replace with your model
    messages=[
        {"role": "system", "content": "You are an expert recruiter."},
        {"role": "user", "content": prompt}
    ],
    max_tokens=150,
    temperature=0.6)
    return response.choices[0].message.content.strip()
