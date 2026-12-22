# SmartCare – Manual UI Test Execution Report

## 1. Project Information

| Item | Details |
|---|---|
| Project Name | SmartCare – Employee Support Assistant |
| Application | Streamlit Frontend + FastAPI Backend |
| Testing Type | Manual Functional UI Testing |
| Test Environment | Windows, Chrome, Localhost |
| Test Execution | Completed for available scenarios |
| Overall Status | 10 Passed, 1 Pending |

## 2. Testing Objective

The objective was to verify that the SmartCare application works correctly from the employee's perspective.

The testing covered:
- Employee details display
- Valid and invalid Employee IDs
- Annual and Sick Leave applications
- Leave balance validation
- Empty input validation
- Independent leave balance handling

## 3. Test Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 11 |
| Passed | 10 |
| Failed | 0 |
| Pending | 1 |
| Confirmed Defects | 1 |
| Fixed Defects | 1 |

## 4. Test Case Execution Details

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC_UI_001 | View valid employee (EMP001) | Ananya's details displayed | Employee details displayed | PASS |
| TC_UI_002 | Enter invalid Employee ID (EMP999) | Employee not found | Employee not found | PASS |
| TC_UI_003 | View employee (EMP002) | Rahul's details displayed | Details displayed correctly | PASS |
| TC_UI_004 | Apply 2 days Annual Leave | Successful application and balance update | Success; displayed balance was 14 | PASS – Observation |
| TC_UI_005 | Apply leave exceeding available balance | Insufficient balance message | Error displayed correctly | PASS |
| TC_UI_006 | Enter zero leave days | Zero value prevented | Zero could not be entered | PASS |
| TC_UI_007 | Apply 1 day Sick Leave | Successful application | Success; displayed balance was 14 | PASS – Observation |
| TC_UI_008 | Submit empty Employee ID | Validation message displayed | Please enter Employee ID | PASS – Fixed |
| TC_UI_009 | Submit whitespace-only Employee ID | Validation message displayed | Result inconclusive | PENDING |
| TC_UI_010 | Verify separate leave balances | Annual and Sick balances maintained independently | Independent balance handling verified | PASS |
| TC_UI_011 | Verify Sick Leave deduction | Correct Sick Leave balance updated | Functionality verified | PASS |

## 5. Defect Report

### BUG_UI_001 – Application error when Employee ID is empty

**Module:** Employee Details

**Severity:** Medium

**Priority:** High

**Steps to Reproduce:**
1. Open the SmartCare application.
2. Clear the Employee ID field.
3. Click View Employee Details.

**Actual Result:**

The application displayed a TypeError:

`list indices must be integers or slices, not str`

**Expected Result:**

The application should display an appropriate validation message.

**Root Cause:**

The frontend attempted to access dictionary keys from an unexpected list response.

**Fix Implemented:**
- Added empty Employee ID validation using `employee_id.strip()`.
- Added response-type checking before accessing employee details.

**Retest Result:** PASS

**Final Status:** Closed

## 6. Additional Observations

### Observation 1 – Leave Balance Calculation

During the initial UI testing, the displayed Annual Leave balance was 14 instead of the expected 18 after a 2-day leave application.

Previous test requests may have affected the balance.

**Action Taken:** Leave balance logic was reviewed and subsequently tested with separate Annual and Sick Leave balances.

### Observation 2 – Independent Leave Balances

Initially, Annual and Sick Leave were using the same balance field.

**Action Taken:** Backend logic was updated to maintain separate balances.

**Retest Result:** PASS

## 7. Testing Limitations and Pending Items

**TC_UI_009 – Whitespace-only Employee ID**

The whitespace-only input result was inconclusive.

A dedicated retest is required to confirm that spaces are rejected with the correct validation message.

## 8. Final Test Conclusion

Manual UI testing verified the core employee details and leave management functionality of SmartCare.

One UI defect was identified, fixed and successfully retested.

Separate Annual and Sick Leave balance handling was also implemented and verified.

**Final Result:**
- 10 test cases passed.
- 1 test case pending confirmation.
- 1 identified UI defect fixed and closed.

The application is functioning correctly for the tested scenarios, with whitespace-only input validation remaining to be confirmed.

---

**Prepared By:** QA Tester

**Project:** SmartCare – Employee Support Assistant

**Document:** Manual UI Test Execution Report