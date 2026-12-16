# Job and Resume Matching

A Python terminal app that extracts criteria from a job posting, reads facts from a resume PDF, and uses BAML and LLMs to compare them.

## Setup

Create and activate a Python virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install baml-py==0.226.3 python-dotenv beautifulsoup4 playwright pypdf
python -m playwright install chromium
```

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
```

The BAML clients try Groq first and use Gemini as a fallback. Configure providers and models in `baml_src/clients.baml`. Keep `.env` out of Git.

Generate the Python client:

```bash
baml-cli generate
```

## Run

```bash
python main.py
```

Enter a job posting URL and the local path to a resume PDF when prompted. The app prints an explanation for each criterion, counts by verdict, and the number fully matched out of the total.

Verdicts are `MATCHED`, `PARTIAL`, `NO_EVIDENCE`, and `EXPLICIT_CONFLICT`. Results reflect the supplied evidence and model judgments, not an employer's ATS score. PDF extraction requires readable text; scanned PDFs need OCR separately.

## Files

- `main.py`: terminal inputs and workflow.
- `extract_job.py`: fetches a posting with Playwright and extracts criteria.
- `extract_resume.py`: reads PDF text and extracts resume facts.
- `grading.py`: compares the extracted criteria and facts.
- `output.py`: prints grades and totals.
- `baml_src/`: prompts, schemas, provider configuration, and generation settings.
- `baml_client/`: generated Python client. Edit the BAML source and run `baml-cli generate` to update it.
