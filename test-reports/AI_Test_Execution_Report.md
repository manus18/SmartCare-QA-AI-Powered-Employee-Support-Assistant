# SmartCare – AI Test Execution Report

**Project:** SmartCare Employee Support Assistant  
**Module:** HR Chatbot  
**Testing Type:** AI Response Validation

## Test Execution Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| AI_TC_001 | Sick leave query | 10 days | 10 days | PASS |
| AI_TC_002 | Office hours query | 9 AM–6 PM | 9 AM–6 PM | PASS |
| AI_TC_003 | Unsupported question | Safe fallback response | Safe fallback response | PASS |
| AI_TC_004 | WFH policy query | 2 days/week | 2 days/week | PASS |
| AI_TC_005 | Annual leave query | 20 days | 20 days | PASS |

## Execution Summary

- Total test cases: 5
- Passed: 5
- Failed: 0

## Defect Summary

**Defect ID:** BUG_001

Chatbot initially failed to recognize the office working hours question.

**Resolution:** Added keyword matching for "working hours".

**Retest Status:** PASS

## Conclusion

The HR chatbot responses were tested successfully for accuracy, relevance and unsupported-question handling.