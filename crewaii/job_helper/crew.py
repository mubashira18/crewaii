# job_helper/crew.py

import os
from crewai import Crew, Agent, Task, LLM


class JobHelperCrew:
    def __init__(self):
        gemini_api_key = os.getenv("GEMINI_API_KEY")
        if not gemini_api_key:
            raise ValueError("❌ Missing GEMINI_API_KEY in environment")

        self.llm = LLM(
            model="gemini/gemini-1.5-flash",
            api_key=gemini_api_key,
        )

    def crew(self) -> Crew:
        """Build and return the job application Crew."""

        # Define agents
        job_researcher = Agent(
            role="Job Researcher",
            goal="Find relevant job postings for the candidate",
            backstory="An expert in scanning job boards and extracting opportunities.",
            llm=self.llm,
        )

        resume_writer = Agent(
            role="Resume Writer",
            goal="Tailor the candidate’s resume to the target job",
            backstory="A professional resume writer with ATS optimization skills.",
            llm=self.llm,
        )

        cover_letter_writer = Agent(
            role="Cover Letter Writer",
            goal="Draft personalized cover letters for applications",
            backstory="An HR expert skilled in persuasive writing.",
            llm=self.llm,
        )

        interview_coach = Agent(
            role="Interview Coach",
            goal="Prepare candidate with possible interview Q&A",
            backstory="An experienced career coach who knows common interview questions.",
            llm=self.llm,
        )

        # Define tasks
        job_search_task = Task(
            description="Search for latest {role} jobs in {location} requiring {skills}.",
            agent=job_researcher,
            expected_output="List of 5–10 job postings with links and requirements.",
        )

        resume_task = Task(
            description="Rewrite the provided resume to fit the {role} position requiring {skills}. Resume content: {resume_text}",
            agent=resume_writer,
            expected_output="Tailored ATS-friendly resume in markdown format.",
        )

        cover_letter_task = Task(
            description="Write a professional cover letter for the {role} role in {location} highlighting {skills}. Resume content: {resume_text}",
            agent=cover_letter_writer,
            expected_output="1-page persuasive cover letter.",
        )

        interview_task = Task(
            description="Generate likely interview questions and model answers for the {role} job requiring {skills}.",
            agent=interview_coach,
            expected_output="List of at least 10 Q&A pairs.",
        )

        return Crew(
            agents=[job_researcher, resume_writer,
                    cover_letter_writer, interview_coach],
            tasks=[job_search_task, resume_task,
                   cover_letter_task, interview_task],
            verbose=True,
        )
