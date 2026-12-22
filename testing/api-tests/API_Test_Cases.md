# SmartCare – API Test Execution

**Tool:** Swagger UI  
**API Framework:** FastAPI

| Test ID | API Scenario | Expected Result | Status |
|---|---|---|---|
| API_TC_001 | Get all employees | HTTP 200 | PASS |
| API_TC_002 | Get valid employee | HTTP 200 | PASS |
| API_TC_003 | Invalid employee ID | HTTP 404 | PASS |
| API_TC_004 | Get leave balance | HTTP 200 | PASS |
| API_TC_005 | Apply annual leave | HTTP 200 | PASS |
| API_TC_006 | Invalid leave type | HTTP 400 | PASS |
| API_TC_007 | Invalid employee leave request | HTTP 404 | PASS |
| API_TC_008 | Zero leave days | HTTP 400 | PASS |
| API_TC_009 | Negative leave days | HTTP 400 | PASS |
| API_TC_010 | Insufficient leave balance | HTTP 400 | PASS |
| API_TC_011 | Apply sick leave | HTTP 200 | PASS |
| API_TC_012 | Verify leave balance after rejection | HTTP 200 | PASS |

## Test Summary

- Total test cases: 12
- Passed: 12
- Failed: 0

## Observation

Annual and Sick Leave requests were tested separately. Invalid requests were rejected without deducting leave balances.