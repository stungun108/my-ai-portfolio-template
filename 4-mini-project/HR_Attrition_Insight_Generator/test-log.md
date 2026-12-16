# Test Log

Record the actual result after running each test. Do not mark a test PASS until you have performed it.

| # | Test input / scenario | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|
| 1 | Valid sample CSV (180 rows) | Dataset accepted and dashboard shown |CSV accepted; dashboard, charts and calculated summary displayed | PASS |
| 2 | Empty CSV | Clear empty-file error |	Empty CSV rejected with a clear error message| PASS |
| 3 | CSV missing `department` | Missing-column error | Application displayed: Missing required columns: department | PASS |
| 4 | Satisfaction score outside 1–4 | Validation error | 	Application rejected score 5 with the message: job_satisfaction must contain whole-number scores from 1 to 4. | PASS |
| 5 | Attrition value other than Yes/No | Validation error | Not run | Not run |
| 6 | Duplicate employee ID | Validation error | Not run | Not run |
| 7 | Department with zero attrition | 0% attrition displayed | Not run | Not run |
| 8 | Department with one employee | Correct 0% or 100% rate | Not run | Not run |
| 9 | Missing Groq API key | Clear configuration error | Not run | Not run |
| 10 | Groq/API failure or invalid response | Friendly error shown; app remains usable | Not run | Not run |

## Prompt improvement and re-test
- Original prompt:
- Change made (one change only):
- Test rerun:
- Did it improve the result? Explain using observed output:
