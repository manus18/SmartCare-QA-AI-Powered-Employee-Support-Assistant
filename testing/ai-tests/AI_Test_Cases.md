# SmartCare – AI Chatbot Test Cases

**Module:** HR Chatbot  
**Testing Type:** Functional and Response Validation

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| AI_TC_001 | Ask about sick leave | Correct leave information | PASS |
| AI_TC_002 | Ask about office working hours | 9 AM–6 PM | PASS |
| AI_TC_003 | Ask unsupported question | Safe fallback response | PASS |
| AI_TC_004 | Ask about WFH policy | 2 days per week | PASS |
| AI_TC_005 | Ask about annual leave | 20 days | PASS |

## Test Summary

- Total test cases: 5
- Passed: 5
- Failed: 0

## Defect Identified

The chatbot initially failed to recognize the phrase "office working hours".

**Resolution:** Updated keyword matching in the backend and successfully retested.

## Conclusion

Chatbot response accuracy, relevance and unsupported-question handling were verified.