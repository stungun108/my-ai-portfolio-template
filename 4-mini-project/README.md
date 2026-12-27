# Individual AI Mini-Project
# HR Attrition Insight Generator

## Student Information

- **Name:** Srishreya Anand
- **Course:** T.I.M.E. Generative AI Module
- **Department:** Electronics and Communication Engineering (ECE)
- **GitHub Username:** stungun108
- **Project ID:** AI-06
- **Project Category:** Individual AI Mini-Project

## About Me

I am an Electronics and Communication Engineering student interested in Python programming, data analytics and Generative AI. Through this project, I explored how AI APIs and data analysis can be combined to build a practical application.

## Project Overview

The HR Attrition Insight Generator is a Python-based Streamlit application that analyses employee attrition patterns and generates an AI-assisted HR report.

It helps users understand employee turnover patterns through statistical analysis, interactive visualisations and evidence-based recommendations.

## Problem Statement

Employee attrition can affect organisational productivity and workforce planning. This project aims to provide an analytical tool that identifies patterns in employee attrition and generates useful insights to support HR decision-making.

## Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- GPT-OSS 120B
- Git and GitHub
- Streamlit Community Cloud

## Key Features

1. CSV upload for employee data.
2. Dataset validation and error handling.
3. Calculation of overall attrition statistics.
4. Attrition analysis by department.
5. Attrition analysis by overtime status.
6. Attrition analysis by job satisfaction.
7. AI-generated leadership briefing.
8. Identification of three major risk factors.
9. Generation of three retention actions.
10. Downloadable HR briefing report.

## AI Integration

The application integrates the Groq API using the `openai/gpt-oss-120b` model.

Pandas performs statistical calculations locally. Only aggregated statistics are sent to the AI model to generate the leadership briefing, risk factors and retention actions.

## Responsible AI Practices

- Employee-level records and IDs are not sent to the AI model.
- Synthetic sample data is used for demonstration.
- Calculated statistics are verified locally using Pandas.
- AI-generated insights are treated as recommendations, not facts.
- Correlation is not treated as proof of causation.
- API keys are stored securely using Streamlit Secrets.

## Project Structure

```text
HR_Attrition_Insight_Generator/
│
├── app.py
├── data/
│   └── employee_attrition.csv
├── prompts/
│   └── attrition_prompt.txt
├── requirements.txt
├── README.md
└── test-log.md
```

## Live Application

[Open HR Attrition Insight Generator](https://my-ai-portfolio-template-4bvhn7ffsrkpcycrrqwbde.streamlit.app/)

## GitHub Repository

[View Project Source Code](https://github.com/stungun108/my-ai-portfolio-template/tree/main/4-mini-project/HR_Attrition_Insight_Generator)

## Learning Outcomes

- Learned to build and deploy a Streamlit application.
- Improved Python and Pandas data-analysis skills.
- Integrated a Generative AI model through an API.
- Understood API key management and deployment secrets.
- Practised data validation and application testing.
- Learned the importance of responsible AI and output verification.

## Conclusion

This project demonstrates how Python-based data analysis and Generative AI can be combined to develop an HR analytics application. It provided practical experience in application development, API integration, deployment and responsible use of AI.
