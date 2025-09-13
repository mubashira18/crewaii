

```markdown
# 🤖 Smart Job Application Assistant (CrewAI + Gemini)

An AI-powered assistant that helps you **find jobs, tailor resumes, write cover letters, and prepare for interviews**.  
Built with [CrewAI](https://github.com/joaomdmoura/crewai), [Google Gemini](https://ai.google.dev/), and [Serper API](https://serper.dev/).

---

## 📂 Project Structure

```

crewaii/
├── main.py                # Entry point for running the assistant
├── .env                   # API keys (Gemini + Serper)
├── requirements.txt       # Python dependencies
└── job\_helper/
├── crew\.py            # CrewAI agent & task definitions
├── utils.py           # Input validation, file helpers
└── ...

````

---

## ⚡ Features

✅ Search for relevant job postings  
✅ Tailor your resume to match job descriptions  
✅ Generate professional cover letters  
✅ Prepare interview Q&A with model answers  
✅ Save results neatly into an `output/` folder  

---

## 🔑 Setup

### 1. Clone repo
```bash
git clone https://github.com/yourusername/crewai-job-helper.git
cd crewaii
````

### 2. Create and activate virtual environment

```bash
python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add API keys

Create a **.env** file in the project root:

```
GEMINI_API_KEY=your_gemini_api_key
SERPER_API_KEY=your_serper_api_key
```

* Get a **Gemini API key** → [Google AI Studio](https://makersuite.google.com/app/apikey)
* Get a **Serper API key** → [Serper.dev](https://serper.dev/)

---

## ▶️ Run the Assistant

```bash
python main.py
```

The app will ask you for:

* Desired **job role** (e.g., `Data Scientist`)
* Preferred **location** (e.g., `Remote`)
* **Skills** (comma-separated, e.g., `python, pandas`)
* Path to your **resume file** (txt/pdf/markdown)

---

## 📁 Output Files

Results are stored in the `output/` folder:

* `01_jobs.md` → List of job postings
* `02_resume.md` → Tailored resume (ATS-friendly)
* `03_cover_letter.md` → Customized cover letter
* `04_interview_prep.md` → Interview Q\&A

---

## 🛠 Example Run

```
📝 Please provide your job search details:

🎯 Enter desired job role: Data Scientist
🌍 Enter preferred location (e.g., Remote, New York): Remote
🛠 Enter your key skills (comma-separated): python, pandas
📄 Path to your resume (txt/pdf/markdown): resume.pdf
```

Outputs will be saved in `output/`.

---

## 📌 Notes

* Resume parsing works best with **.txt** or **.md**. If you use **.pdf**, text extraction may be imperfect.
* Make sure your `.env` contains valid API keys before running.
* CrewAI orchestrates multiple AI agents (Researcher, Resume Writer, Cover Letter Writer, Interview Coach).

---

## 💡 Future Enhancements

* Add job board API integrations (LinkedIn, Indeed, etc.)
* GUI or web-based frontend for easier use
* Multi-language support for resumes & cover letters

---

## ✨ Credits

* [CrewAI](https://github.com/joaomdmoura/crewai) for multi-agent orchestration
* [Google Gemini](https://ai.google.dev/) for LLM intelligence
* [Serper API](https://serper.dev/) for job-related web search

---

🚀 **Smart Job Application Assistant** — Your AI career co-pilot!
