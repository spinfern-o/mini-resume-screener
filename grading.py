from baml_client import b 
from baml_client.types import CriterionGrade
from dotenv import load_dotenv

load_dotenv()

async def Grading(job: str, resume: str)->list[CriterionGrade]:
    result = await b.GradeResumeAgainstJob(job, resume)
    return result