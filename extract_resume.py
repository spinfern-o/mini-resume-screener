from pypdf import PdfReader
from dotenv import load_dotenv
from baml_client import b
from baml_client.types import ResumeFact
load_dotenv()

def read_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)

async def resume_reader(link: str) -> list[ResumeFact]:
    resume_text = read_pdf(link)
    result = await b.ExtractResumeFacts(resume_text)
    return result