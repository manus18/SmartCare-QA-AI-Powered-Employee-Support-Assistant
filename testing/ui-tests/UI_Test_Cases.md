# SmartCare – UI Test Execution

**Module:** Employee Support and Leave Management  
**Testing Type:** Manual UI Testing

| Test ID | Test Scenario | Test Data | Expected Result | Status |
|---|---|---|---|---|
| UI_TC_001 | View employee details | EMP001 | Ananya's details displayed | PASS |
| UI_TC_002 | Invalid employee ID | EMP999 | Employee not found message | PASS |
| UI_TC_003 | View another employee | EMP002 | Rahul's details displayed | PASS |
| UI_TC_004 | Apply annual leave | 2 days | Leave application successful | PASS |
| UI_TC_005 | Apply excess annual leave | 25 days | Insufficient balance error | PASS |
| UI_TC_006 | Enter zero leave days | 0 days | Invalid input prevented | PASS |
| UI_TC_007 | Apply sick leave | 1 day | Leave application successful | PASS |
| UI_TC_008 | Submit empty employee ID | Blank | Validation message displayed | PASS |
| UI_TC_009 | Submit whitespace employee ID | Spaces only | Employee ID validation | PENDING |
| UI_TC_010 | Verify separate leave balances | Annual and Sick | Balances handled independently | PASS |
| UI_TC_011 | Verify sick leave deduction | 2 days | Sick balance reduced correctly | PASS |

## Test Execution Summary

- Total test cases: 11
- Passed: 10
- Pending: 1
- Failed: 0

## Observation

Annual and Sick Leave balances were verified independently. Empty employee ID validation was also verified.

## Pending Item

UI_TC_009 requires a proper whitespace-only input retest.