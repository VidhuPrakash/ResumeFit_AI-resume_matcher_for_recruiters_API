import os
from dotenv import load_dotenv
from fastapi import FastAPI, File, UploadFile, Form
from openai import OpenAI

from app.models import  ReviewResponse
from app.prompts import build_prompt
from app.scraper import extract_pdf_text
import json

load_dotenv()

MODEL = os.getenv("MODEL_NAME")
BASE_URL = os.getenv("OLLAMA_BASE_URL")
API_KEY = os.getenv("OLLAMA_API_KEY")

client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

app = FastAPI(title="Profile Reviewer API")
@app.post("/review", response_model=ReviewResponse)
async def review_candidate(
    job_description: str = Form(...),
    resume: UploadFile = File(...)
):

    resume_text = extract_pdf_text(resume.file)

    if not resume_text:
        return {
            "suitable": False,
            "reason": "Resume PDF contains no readable text.",
            "strengths": []
        }

  
    prompt = build_prompt(job_description, resume_text)


    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a strict recruitment evaluator."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}   # JSON mode
    )

    raw = response.choices[0].message.content

    try:
        parsed = json.loads(raw)
    except:
        return {
            "suitable": False,
            "reason": "Model returned invalid JSON.",
            "strengths": []
        }

    return parsed
