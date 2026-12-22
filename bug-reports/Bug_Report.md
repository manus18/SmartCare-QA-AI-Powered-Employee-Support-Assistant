# SmartCare – Bug Report

**Bug ID:** BUG_001

**Title:** Chatbot fails to recognize office working hours question.

**Module:** HR Chatbot

**Severity:** Low

**Steps to Reproduce:**
1. Open SmartCare.
2. Navigate to HR Chatbot.
3. Enter: "What are the office working hours?"
4. Click Ask.

**Expected Result:** Office hours are 9 AM to 6 PM.

**Actual Result:** Chatbot returned an unsupported-question response.

**Root Cause:** Missing keyword matching for "working hours".

**Fix:** Added the keyword condition in the backend.

**Retest Result:** PASS

**Status:** Closed