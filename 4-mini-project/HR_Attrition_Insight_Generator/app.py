import json
import os
from pathlib import Path
 
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="HR Attrition Insight Generator", page_icon="📊", layout="wide")

REQUIRED_COLUMNS = [
    "emp_id", "department", "years_at_company", "monthly_income",
    "overtime", "job_satisfaction", "attrition"
]
VALID_YES_NO = {"yes", "no"}


def validate_data(data: pd.DataFrame):
    """Return a list of validation errors. Do not send raw employee rows to AI."""
    errors = []
    if data.empty:
        return ["The uploaded CSV is empty."]

    missing = [col for col in REQUIRED_COLUMNS if col not in data.columns]
    if missing:
        return [f"Missing required columns: {', '.join(missing)}"]

    if data[REQUIRED_COLUMNS].isnull().any().any():
        errors.append("Required columns contain blank/missing values.")

    if data["emp_id"].duplicated().any():
        errors.append("Employee IDs must be unique.")

    for col in ["overtime", "attrition"]:
        values = set(data[col].dropna().astype(str).str.strip().str.lower())
        if not values.issubset(VALID_YES_NO):
            errors.append(f"{col} must contain only Yes or No.")

    satisfaction = pd.to_numeric(data["job_satisfaction"], errors="coerce")
    if satisfaction.isna().any() or not satisfaction.between(1, 4).all():
        errors.append("job_satisfaction must contain whole-number scores from 1 to 4.")

    years = pd.to_numeric(data["years_at_company"], errors="coerce")
    income = pd.to_numeric(data["monthly_income"], errors="coerce")
    if years.isna().any() or (years < 0).any():
        errors.append("years_at_company must contain non-negative numbers.")
    if income.isna().any() or (income < 0).any():
        errors.append("monthly_income must contain non-negative numbers.")

    if len(data) < 150:
        errors.append(f"At least 150 employee records are required; found {len(data)}.")

    return errors


def make_summary(data: pd.DataFrame):
    """Compute all figures locally with Pandas."""
    df = data.copy()
    df["attrition"] = df["attrition"].astype(str).str.strip().str.title()
    df["overtime"] = df["overtime"].astype(str).str.strip().str.title()
    df["job_satisfaction"] = pd.to_numeric(df["job_satisfaction"]).astype(int)

    def grouped_stats(column):
        result = df.groupby(column, dropna=False).agg(
            total_employees=("emp_id", "count"),
            employees_left=("attrition", lambda values: (values == "Yes").sum())
        ).reset_index()
        result["attrition_rate_percent"] = (
            result["employees_left"] / result["total_employees"] * 100
        ).round(2)
        return result

    overall_left = int((df["attrition"] == "Yes").sum())
    overall = {
        "total_employees": int(len(df)),
        "employees_left": overall_left,
        "overall_attrition_rate_percent": round(overall_left / len(df) * 100, 2)
    }
    return overall, grouped_stats("department"), grouped_stats("overtime"), grouped_stats("job_satisfaction")


def get_ai_report(overall, department_stats, overtime_stats, satisfaction_stats):
    api_key = st.secrets.get("GROQ_API_KEY", None) if hasattr(st, "secrets") else None
    api_key = api_key or os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Groq API key not found. Add GROQ_API_KEY to .env or Streamlit Secrets.")

    # Only aggregated tables are included. No employee IDs or individual employee rows are sent.
    aggregate_payload = {
        "overall": overall,
        "department": department_stats.to_dict(orient="records"),
        "overtime": overtime_stats.to_dict(orient="records"),
        "job_satisfaction": satisfaction_stats.to_dict(orient="records")
    }

    prompt_template = (Path(__file__).resolve().parent / "prompts" / "attrition_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt_template + "\n\nAGGREGATED DATA (JSON):\n" + json.dumps(aggregate_payload, ensure_ascii=False)

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "You are a careful HR analytics assistant. Follow the requested JSON schema exactly."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        response_format={"type": "json_object"}
    )
    content = response.choices[0].message.content
    result = json.loads(content)

    if not isinstance(result.get("briefing"), str):
        raise ValueError("AI response is missing a valid briefing.")
    if len(result["briefing"].split()) > 200:
        raise ValueError("AI briefing exceeded the 200-word limit.")
    if not isinstance(result.get("risk_factors"), list) or len(result["risk_factors"]) != 3:
        raise ValueError("AI response must contain exactly three risk factors.")
    if not isinstance(result.get("retention_actions"), list) or len(result["retention_actions"]) != 3:
        raise ValueError("AI response must contain exactly three retention actions.")
    for item in result["retention_actions"]:
        if not all(key in item for key in ("action", "target_group", "reason")):
            raise ValueError("Each retention action must include action, target_group and reason.")
    return result


st.title("📊 HR Attrition Insight Generator")
st.caption("Upload an employee CSV to explore attrition patterns and generate an evidence-based HR briefing.")

uploaded_file = st.file_uploader("Upload employee_attrition.csv", type=["csv"])

if uploaded_file is None:
    st.info("Upload a CSV containing the seven required columns. A synthetic sample is available in the project's data folder.")
    st.stop()

try:
   if uploaded_file.size == 0:
       st.error("The uploaded CSV file is empty. Please upload a valid CSV file.")
       st.stop()
   df = pd.read_csv(uploaded_file)
except Exception as exc:
    st.error(f"Could not read this CSV file: {exc}")
    st.stop()

errors = validate_data(df)
if errors:
    for error in errors:
        st.error(error)
    st.stop()

st.success(f"Dataset validated: {len(df)} employee records.")
with st.expander("Preview uploaded dataset"):
    st.dataframe(df.head(20), use_container_width=True)

overall, department_stats, overtime_stats, satisfaction_stats = make_summary(df)

st.subheader("Company overview")
c1, c2, c3 = st.columns(3)
c1.metric("Total employees", f"{overall['total_employees']:,}")
c2.metric("Employees who left", f"{overall['employees_left']:,}")
c3.metric("Overall attrition rate", f"{overall['overall_attrition_rate_percent']:.2f}%")

st.subheader("Attrition analysis")
left, right = st.columns(2)
with left:
    st.markdown("**Attrition rate by department (%)**")
    st.bar_chart(department_stats.set_index("department")["attrition_rate_percent"])
with right:
    st.markdown("**Attrition rate by overtime (%)**")
    st.bar_chart(overtime_stats.set_index("overtime")["attrition_rate_percent"])

st.markdown("**Attrition rate by job satisfaction (%)**")
st.bar_chart(satisfaction_stats.set_index("job_satisfaction")["attrition_rate_percent"])

with st.expander("View calculated summary tables"):
    st.write("Department")
    st.dataframe(department_stats, use_container_width=True)
    st.write("Overtime")
    st.dataframe(overtime_stats, use_container_width=True)
    st.write("Job satisfaction")
    st.dataframe(satisfaction_stats, use_container_width=True)

st.subheader("AI-generated HR insights")
if st.button("Generate leadership briefing", type="primary"):
    try:
        with st.spinner("Generating insights from aggregated statistics..."):
            report = get_ai_report(overall, department_stats, overtime_stats, satisfaction_stats)
        st.session_state["hr_report"] = report
    except Exception as exc:
        st.error(f"Could not generate the AI report: {exc}")

report = st.session_state.get("hr_report")
if report:
    st.markdown("#### Leadership briefing")
    st.write(report["briefing"])

    st.markdown("#### Top three risk factors")
    for index, item in enumerate(report["risk_factors"], start=1):
        if isinstance(item, dict):
            st.markdown(f"**{index}. {item.get('factor', 'Risk factor')}**")
            st.write(item.get("supporting_figure", ""))
        else:
            st.write(f"{index}. {item}")

    st.markdown("#### Three retention actions")
    for item in report["retention_actions"]:
        st.markdown(f"**Action:** {item['action']}")
        st.write(f"**Target group:** {item['target_group']}")
        st.write(f"**Reason:** {item['reason']}")

    download_text = (
        "HR ATTRITION LEADERSHIP BRIEFING\n\n"
        + report["briefing"]
        + "\n\nTOP RISK FACTORS\n"
        + "\n".join(str(x) for x in report["risk_factors"])
        + "\n\nRETENTION ACTIONS\n"
        + json.dumps(report["retention_actions"], indent=2)
        + "\n\nNote: Correlation does not prove causation."
    )
    st.download_button(
        "Download HR briefing (.txt)",
        data=download_text,
        file_name="HR_Attrition_Briefing.txt",
        mime="text/plain"
    )

st.caption("Responsible AI: results describe associations in the supplied data. Correlation does not prove causation. Use synthetic or properly anonymised data only.")
