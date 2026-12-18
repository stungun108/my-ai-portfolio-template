
## 3. Productivity Samples

I used AI tools to create three productivity samples based on my HR Attribution insight genreator mini-project. Each output was manually checked against my project README, application screenshots, and test results.

### 3.1 AI-Generated Project Summary

**Source:** `../4-ai-mini-project/src/expense-budget-advisor/README.md`

**Summary:**

- Accepts employee attrition data through a CSV file and analyses employee information using pandas.

Uses Python and Streamlit to provide an interactive dashboard for exploring employee attrition patterns.

Calculates attrition rates and identifies patterns based on department, job satisfaction, and overtime.

Uses the Groq API with the openai/gpt-oss-120b model to generate an AI-powered leadership briefing and employee retention suggestions.

Uses pandas for numerical calculations, while AI is used to interpret the aggregated results and generate natural-language insights.

Analyses a synthetic dataset containing 180 employee records.

Key Findings:
Overall attrition rate: 20.00% (36 out of 180 employees).

Job satisfaction score 1: 43.75% attrition (14 out of 32 employees).

Engineering department: 31.43% attrition (11 out of 35 employees).

Employees working overtime: 30.00% attrition (21 out of 70 employees).

**Key Takeaway:**

The application combines pandas-based data analysis with AI-generated explanations to help organisations understand employee attrition patterns and identify possible areas for retention improvement.

**Manual Verification:**

- [x] Project name and technologies match the project implementation.
- [x] Dataset size matches the sample dataset.
- [x] Privacy filtering rules match the implementation.
- [x] No unsupported external facts were added.
- [x] The prompt modification produced no measurable improvement.

---

### 3.2 AI-Generated Professional Email

**Purpose:** Share my GitHub portfolio with my trainer and request a convenient project demonstration slot.

**Subject:** Submission of AI Portfolio and Request for Demo Slot

Dear Sir/Madam,

I have completed my Generative AI individual deliverables for Batch TI10.

My GitHub portfolio, including the HR Attrition Insight Generator mini-project, is available here:

**Portfolio:** [My GitHub Portfolio] https://github.com/stungun108/my-ai-portfolio-template

The portfolio includes my prompt templates, AI-assisted coding improvements, productivity samples, mini-project with test results, and project reflection.

Could you please let me know a convenient time slot this week for my project demonstration?

Thank you for your time and guidance.

Regards,  
Srishreya Anand

**Manual Verification:**

- [x] GitHub portfolio link opens the correct repository.
- [x] Name and batch details are accurate.
- [x] Email is under 120 words.
- [x] Every deliverable mentioned is included in the portfolio.
- [x] The email does not make unsupported claims.

---

### 3.3 AI-Generated Presentation Outline

**Topic:** 3-Minute Project Demonstration – Personal Expense Budget Advisor

#### Slide 1 – Problem

-Employee attrition is a major challenge for organisations.

Analysing employee data manually can make it difficult to identify patterns.

HR teams need a simple way to understand which departments or employee groups show higher attrition rates.



#### Slide 2 – Solution
Developed an interactive HR Attrition Insight Generator using Python and Streamlit.

Uses pandas to process employee data and calculate attrition rates.

Displays department-wise, overtime-wise, and job-satisfaction-wise analysis.

Uses the Groq API and AI model to generate leadership briefings and retention suggestions.
#### Slide 3 – Live Demonstration

Dataset: 180 synthetic employee records.

Overall attrition: 20.00% (36 employees).

Job satisfaction score 1: 43.75% attrition.

Engineering department: 31.43% attrition.

Overtime employees: 30.00% attrition.

Demonstrates CSV upload, data analysis, interactive dashboard, and AI-generated insights.

#### Slide 4 – Testing and Results

Tested CSV upload and data validation.

Checked missing columns, invalid values, and duplicate employee IDs.

Tested edge cases such as departments with zero attrition and departments with only one employee.

Tested missing API configuration and invalid model/API responses.

Covered 10 test scenarios during project testing.

Improved the AI prompt to rank risk factors based on observed attrition rates rather than employee counts.
#### Slide 5 – Responsible AI

- Uses synthetic employee data for demonstration.

pandas performs numerical calculations to maintain consistency.

Only aggregated results are sent to the AI model, not individual employee records.

AI-generated insights are checked against actual numerical results.

Avoids treating statistical patterns as proof of cause and effect.

API credentials are stored separately using Streamlit Secrets. 

#### Slide 6 – Future Improvements

- Introduce month-by-month attrition trend analysis.

Add comparisons across departments over longer periods.

Improve error messages for missing or incorrect API configurations.

Add PDF report export functionality.

Test the application using larger and more varied datasets.

Manual Verification:
**Manual Verification:**

- [x] Dataset size matches the project dataset.
- [x] Blank category count matches the sample dataset.
- [x] Net spending matches the application screenshot.
- [x] Offline testing result matches the presentation.
- [x] Both prompt accuracy results match the README.
- [x] The presentation follows the intended six-slide sequence.

---

### 3.4 Overall Reflection

These three samples demonstrate how I used AI for summarising technical information, preparing professional communication, and organising a project presentation.

An important lesson from this activity was that AI-generated content should not be accepted without checking it against the actual project. I manually verified the technical details, numerical results, links, and claims before including these samples in my portfolio.

**My Approach:** Use AI to improve productivity, but take responsibility for verifying the final output.
