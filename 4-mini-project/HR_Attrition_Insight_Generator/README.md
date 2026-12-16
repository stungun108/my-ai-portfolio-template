# HR Attrition Insight Generator

A Streamlit mini-project that calculates employee attrition statistics with Pandas and uses the Groq API to draft an evidence-backed HR briefing.

## Requirements
- Python 3.10+
- Groq API key
- Internet connection for the AI briefing

## Setup (Windows PowerShell)
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit `.env` and replace the placeholder with your Groq API key. Never commit `.env`.

## Run
```powershell
streamlit run app.py
```
Upload `data/employee_attrition.csv` in the app.

## Dataset
The sample CSV contains synthetic records only. Required columns:
`emp_id`, `department`, `years_at_company`, `monthly_income`, `overtime`, `job_satisfaction`, `attrition`.
At least 150 records are required.

## AI and privacy workflow
Pandas calculates counts and attrition rates locally. Only aggregated summary tables are sent to Groq; employee-level rows and IDs are not sent. The model is asked for a briefing (maximum 200 words), three figure-backed risk factors, and three retention actions in JSON.

The output describes associations, not proven causes. Correlation does not prove causation. Do not upload real personal or confidential employee data.

## Deployment
Deploy the repository using Streamlit Community Cloud. Add `GROQ_API_KEY` in the app's Secrets settings. Do not place the key in source code or GitHub.

## Before submission
- Run and document at least 10 tests in `test-log.md`.
- Include the actual model name used.
- Make one prompt change, rerun relevant tests, and record honestly whether it helped.
- Verify the deployed app works end-to-end.
