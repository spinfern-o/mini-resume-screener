import asyncio
import json

from extract_job import extract_job_from_url
from extract_resume import resume_reader
from grading import Grading
from output import grading
from dotenv import load_dotenv
from baml_client import b
load_dotenv()

async def main():
    url = input("Enter job posting link: ").strip()
    resume = input("Enter resume PDF path: ").strip().strip("'\"")

    if not url or not resume:
        print("Please provide both inputs")
        return

    job_responsibilities = await extract_job_from_url(url)
    resume_key = await resume_reader(resume)

    if not job_responsibilities or not resume_key:
        print("Extraction returned nothing")
        return
        
    job_json = json.dumps([item.model_dump() for item in job_responsibilities]) #converts to json
    resume_json = json.dumps([item.model_dump() for item in resume_key])

    graded = await Grading(job_json, resume_json)
    grading(graded)


if __name__ == "__main__":
    asyncio.run(main())
