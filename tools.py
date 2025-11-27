# tools.py
from langchain.tools import StructuredTool
from pydantic import BaseModel
from typing import List


# ----------- Skills Gap ----------------
class SkillsGapInput(BaseModel):
    user_skills: List[str]
    target_job: str


def skills_gap_fn(input: SkillsGapInput) -> str:
    user = set([s.lower() for s in input.user_skills])
    reqs = {
        "data scientist": ["python", "sql", "statistics", "machine learning", "pandas"],
        "software engineer": ["python", "java", "git", "algorithms"],
    }
    required = set(reqs.get(input.target_job.lower(), []))
    missing = required - user
    return f"Missing skills: {list(missing)}"


skills_gap_analyzer = StructuredTool(
    name="Skills_Gap_Analyzer",
    func=skills_gap_fn,
    description="Analyze skill gaps. Input: user_skills list + target_job",
    args_schema=SkillsGapInput,
)


# ----------- Resume Scorer -----------
class ResumeScoreInput(BaseModel):
    resume_text: str


def resume_scorer_fn(input: ResumeScoreInput) -> str:
    score = 5
    if "experience" in input.resume_text.lower():
        score += 2
    return f"Resume Score: {min(score,10)}/10"


resume_scorer = StructuredTool(
    name="Resume_Scorer",
    func=resume_scorer_fn,
    description="Score resume text.",
    args_schema=ResumeScoreInput,
)


# ----------- Salary Estimator ----------
class SalaryInput(BaseModel):
    job_title: str
    location: str
    years: int


def salary_fn(input: SalaryInput) -> str:
    base = 70000 + input.years * 3000
    return f"Estimated salary in {input.location}: ${base:,}"


salary_estimator = StructuredTool(
    name="Salary_Estimator",
    func=salary_fn,
    description="Estimate salary.",
    args_schema=SalaryInput,
)


# ----------- Interview Generator --------
class InterviewInput(BaseModel):
    role: str
    difficulty: str
    num_questions: int


def interview_fn(input: InterviewInput) -> str:
    return "\n".join([f"Q{i+1} for {input.role}" for i in range(input.num_questions)])


interview_question_generator = StructuredTool(
    name="Interview_Question_Generator",
    func=interview_fn,
    description="Generate interview questions.",
    args_schema=InterviewInput,
)


TOOLS = [
    skills_gap_analyzer,
    resume_scorer,
    salary_estimator,
    interview_question_generator,
]
