import os
import re


def read_resume(resume_path: str) -> str:
    """Read resume text (supports .pdf, .txt, .md)."""
    ext = resume_path.lower().split(".")[-1]

    if ext in ["txt", "md"]:
        with open(resume_path, "r", encoding="utf-8") as f:
            return f.read()

    elif ext == "pdf":
        try:
            from PyPDF2 import PdfReader
        except ImportError:
            raise ImportError("⚠️ Please install PyPDF2: pip install PyPDF2")

        reader = PdfReader(resume_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        if not text.strip():
            raise ValueError("❌ Could not extract text from PDF resume")
        return text
    else:
        raise ValueError("❌ Resume must be a PDF, TXT, or Markdown file")


def validate_inputs(role: str, location: str, skills: str, resume_path: str):
    """Validate and sanitize inputs for job search."""
    validated = {}

    role = role.strip()
    if not role:
        raise ValueError("Role cannot be empty")
    validated["role"] = role

    location = location.strip() or "remote"
    validated["location"] = location

    skills = skills.strip()
    if not skills:
        raise ValueError("Skills cannot be empty")
    validated["skills"] = skills

    resume_path = resume_path.strip().strip('"')
    if not os.path.exists(resume_path):
        raise ValueError(f"Resume file not found at: {resume_path}")

    # ✅ Provide both keys: old (resume_path) and new (resume_text)
    validated["resume_path"] = resume_path
    validated["resume_text"] = read_resume(resume_path)

    return validated


def create_output_directory(base_dir: str = "output"):
    """Create output directory if it doesn't exist."""
    os.makedirs(base_dir, exist_ok=True)
    return base_dir
