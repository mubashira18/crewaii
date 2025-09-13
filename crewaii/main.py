#!/usr/bin/env python3
"""
AI-Powered Job Application Assistant using CrewAI
Builds job search results, tailored resume, cover letter, and interview prep.
"""

from job_helper.utils import validate_inputs, create_output_directory
from job_helper.crew import JobHelperCrew
import os
import sys
from datetime import datetime
from dotenv import load_dotenv
import asyncio
import browser_use
from langchain_google_genai import ChatGoogleGenerativeAI
from job_helper.crew import JobHelperCrew


# Add project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


dotenv_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path=dotenv_path)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")


def print_banner():
    """Print application banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║            🤖 SMART JOB APPLICATION ASSISTANT 🤖            ║
    ║      AI-Powered Job Search • Resume • Cover Letter • Prep     ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def get_user_inputs():
    """Collect and validate user inputs"""
    print("\n📝 Please provide your job search details:\n")

    try:
        role = input("🎯 Enter desired job role: ").strip()
        location = input(
            "🌍 Enter preferred location (e.g., Remote, New York): ").strip()
        skills = input("🛠 Enter your key skills (comma-separated): ").strip()
        resume_path = input(
            "📄 Path to your resume (txt/pdf/markdown): ").strip()

        validated_inputs = validate_inputs(role, location, skills, resume_path)

        # Summary
        print("\n" + "=" * 60)
        print("📋 JOB SEARCH SUMMARY:")
        print(f"   🎯 Role: {validated_inputs['role']}")
        print(f"   🌍 Location: {validated_inputs['location']}")
        print(f"   🛠 Skills: {validated_inputs['skills']}")
        print("=" * 60)

        confirm = input(
            "\n✅ Is this information correct? (y/n): ").lower().strip()
        if confirm != "y":
            print("❌ Please restart and enter the correct information.")
            return None

        return validated_inputs

    except ValueError as e:
        print(f"❌ Error: {e}")
        return None
    except KeyboardInterrupt:
        print("\n\n👋 Job search cancelled.")
        return None


def check_environment():
    """Check if required environment variables are set"""
    missing_vars = []

    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        missing_vars.append("GEMINI_API_KEY")

    if not SERPER_API_KEY or SERPER_API_KEY == "your_serper_api_key_here":
        missing_vars.append("SERPER_API_KEY")

    if missing_vars:
        print("❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n🔧 Please update your .env file with valid API keys.")
        return False

    return True


def save_output(filename: str, content: str, output_dir: str = "output"):
    """Save agent output into a markdown file safely."""
    if not content or not str(content).strip():
        content = "⚠️ No content generated."
    filepath = os.path.join(output_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(str(content))
    print(f"✅ Saved: {filepath}")


def run_job_assistant():
    """Main function to run the job application crew"""
    try:
        print("🚀 Starting job assistant process...")

        # Get inputs
        validated_inputs = get_user_inputs()
        if not validated_inputs:
            return False

        # Create output directory
        output_dir = create_output_directory()

        # Initialize crew
        print("🤖 Initializing AI job agents...")
        job_helper = JobHelperCrew()

        print("📊 Running comprehensive job application tasks...")
        crew = job_helper.crew()
        results = crew.kickoff(inputs=validated_inputs)

        # Unpack results (if crew returns dict-like)
        job_results = results.get("job_search") if isinstance(
            results, dict) else results
        tailored_resume = results.get(
            "resume") if isinstance(results, dict) else None
        cover_letter = results.get("cover_letter") if isinstance(
            results, dict) else None
        interview_prep = results.get(
            "interview_prep") if isinstance(results, dict) else None

        # Save outputs
        save_output("01_jobs.md", job_results, output_dir)
        save_output("02_resume.md", tailored_resume, output_dir)
        save_output("03_cover_letter.md", cover_letter, output_dir)
        save_output("04_interview_prep.md", interview_prep, output_dir)

        print("\n🎉 Job assistant completed successfully!")
        print("📁 Check the 'output' folder for results:")
        print("   📄 01_jobs.md - List of job postings")
        print("   📄 02_resume.md - Tailored resume")
        print("   📄 03_cover_letter.md - Customized cover letter")
        print("   📄 04_interview_prep.md - Interview Q&A")

        return True

    except Exception as e:
        print(f"❌ Error during job assistant: {e}")
        return False


def main():
    """Main entry point"""
    print_banner()

    if not check_environment():
        return

    run_job_assistant()

    print(f"\n🎊 Thank you for using Smart Job Application Assistant!")


if __name__ == "__main__":
    main()
