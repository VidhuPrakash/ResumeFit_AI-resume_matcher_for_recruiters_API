
# 📄 ResumeFit AI – Resume vs Job Description Matching API for recruiters (FastAPI + Ollama)

ResumeFit AI is a lightweight, local, open-source **Resume Evaluation API**
that analyzes a candidate’s **resume.pdf** against a **job description**
and returns a strict, ATS-style decision:

* **Is the candidate suitable?**
* **Which required skills are missing?**
* **What strengths match the role?**

Powered by **FastAPI + Ollama** using efficient local models like **Phi-3 Mini**,
this project runs completely offline and is ideal for recruiters, HR tools, and portfolio projects.

---

## 🚀 Features

* ✔ Upload **resume.pdf**
* ✔ Add **job description text**
* ✔ Extract text using `pdfplumber`
* ✔ Strict ATS-style evaluation (no hallucinations)
* ✔ JSON-only model output (production safe)
* ✔ Local LLM inference (0 cost)
* ✔ Works offline using Ollama

---

## 🛠 Tech Stack

| Component           | Technology                     |
| ------------------- | ------------------------------ |
| Backend API         | FastAPI                        |
| AI Model            | Ollama (phi3-mini recommended) |
| PDF Text Extraction | pdfplumber                     |
| Model Serving       | Uvicorn                        |
| Output Format       | JSON (strict)                  |

---

## 📦 Project Structure

```
linkedin-reviewer/
│── app/
│   ├── main.py
│   ├── models.py
│   ├── prompts.py
│── requirements.txt
│── README.md
│── .env
```

---

## 📥 Installation

### 1️⃣ Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/resume-fit-ai.git
cd resume-fit-ai
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

Activate:

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Install Ollama + Model

### Install Ollama

Download: [https://ollama.com/download](https://ollama.com/download)

### Pull recommended model (Phi-3 Mini)

```bash
ollama pull phi3:mini
```

Start Ollama service:

```bash
ollama serve
```

---

## ⚙️ Environment Variables

Create `.env`:

```
MODEL_NAME=phi3:mini
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_API_KEY=ollama
```

---

## ▶️ Run FastAPI

```bash
uvicorn app.main:app --reload
```

API accessible at:

👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

(Full Swagger UI)

---

## 📤 API Usage

### **POST /review**

Upload a PDF + job description.

#### Form-data fields:

| Field             | Type | Description           |
| ----------------- | ---- | --------------------- |
| `job_description` | Text | The JD from recruiter |
| `resume`          | File | Candidate resume.pdf  |

#### Example Response:

```json
{
  "suitable": false,
  "reason": "Missing required skills: Flutter, Dart, Firebase",
  "strengths": ["React", "Node.js"]
}
```

---

## 🎯 Strict ATS Evaluation Logic

The model follows strict rules:

* Must match **80%+ required skills**
* Missing **any core skill** → `suitable: false`
* No guessing or hallucinating
* Only skills written in PDF are considered
* JSON-only response enforced

---

## 📦 Recommended Models

| Model            | Size   | Notes                      |
| ---------------- | ------ | -------------------------- |
| **phi3:mini**    | ~2GB   | Best accuracy/size balance |
| mistral:instruct | ~4GB   | Better reasoning, heavier  |
| llama3.2:3b      | ~2.7GB | Good general model         |

Use:

```bash
ollama pull phi3:mini
```

---

## ❗ Troubleshooting

### ❌ "resume field required"

Use **multipart/form-data** (not JSON) when uploading PDF.

### ❌ PDF returns empty text

Resume may be scanned → use OCR version of pdfplumber.

### ❌ Invalid JSON

Models sometimes hallucinate → JSON-only mode enabled using:

```python
response_format={"type": "json_object"}
```

---

## 🤝 Contributing

Pull requests are welcome!
You can improve:

* Resume scoring
* Missing skills extraction
* Multi-candidate comparison
* Next.js UI dashboard
* Database integration

---

## 📜 License

MIT License — free to use, modify, deploy.

---

## ⭐ Support

If this project helped you, consider giving it a ⭐ on GitHub!

---
