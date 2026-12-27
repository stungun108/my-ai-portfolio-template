# Test Log – HR Attrition Insight Generator

All ten test cases were executed and passed.

| # | Test input / scenario | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|
| 1 | Valid sample CSV (180 rows) | Dataset accepted and dashboard shown | CSV accepted; dashboard, charts and calculated summary displayed. | PASS |
| 2 | Empty CSV | Clear empty-file error | Empty CSV rejected with a clear error message. | PASS |
| 3 | CSV missing `department` | Missing-column error | Application displayed a missing required column error. | PASS |
| 4 | Satisfaction score outside 1–4 | Validation error | Application rejected the invalid score and displayed a validation message. | PASS |
| 5 | Attrition value other than Yes/No | Validation error | Application rejected the invalid attrition value and displayed a validation message. | PASS |
| 6 | Duplicate employee ID | Validation error | Application rejected duplicate employee IDs. | PASS |
| 7 | Department with zero attrition | 0% attrition displayed | Application correctly displayed a 0% attrition rate. | PASS |
| 8 | Department with one employee | Correct 0% or 100% rate | Application correctly calculated the attrition rate for a department with one employee. | PASS |
| 9 | Missing Groq API key | Clear configuration error | Application displayed a clear API key configuration error. | PASS |
| 10 | Groq/API failure or invalid response | Friendly error shown; app remains usable | Application handled the error and displayed an appropriate error message. | PASS |

## Prompt Improvement and Re-test

- **Original prompt:** The initial prompt instructed the AI to generate an HR leadership briefing, identify risk factors and suggest retention actions using aggregated employee attrition statistics.
- **Change made:** Refined the prompt to require structured JSON output with exactly three risk factors and three retention actions, supported by the supplied statistics.
- **Test rerun:** Tested the updated prompt through the Streamlit application using the sample employee dataset.
- **Result:** The application generated the leadership briefing, three risk factors and three retention actions in the expected format.

## Conclusion

All ten test cases passed. The application successfully validates employee data, calculates attrition statistics, handles configuration and API errors, and generates AI-assisted HR insights.
