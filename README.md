# SmartCare – Employee Support Assistant

## Project Overview
SmartCare is a simple employee support application built to practise software testing across the frontend, backend APIs, and chatbot responses.

## Features
- View employee details.
- Check annual leave balance.
- Submit annual and sick leave requests.
- Ask basic HR policy questions through a rule-based chatbot.

## Technologies Used
- **Frontend:** Python, Streamlit
- **Backend:** Python, FastAPI
- **API Testing:** Postman
- **UI Testing:** Manual Testing
- **Automation Practice:** Python unittest
- **Version Control:** Git and GitHub

## Project Structure

```text
SmartCare AI QA/
│
├── application/
│   ├── backend/
│   │   └── main.py
│   └── frontend/
│       └── app.py
│
├── testing/
│   ├── ui-tests/
│   │   └── UI_Test_Cases.md
│   ├── api-tests/
│   │   └── API_Test_Cases.md
│   └── ai-tests/
│       └── AI_Test_Cases.md
│
├── bug-reports/
│   └── Bug_Report.md
│
├── test-reports/
│   ├── Manual_UI_Test_Execution_Report.md
│   └── AI_Test_Execution_Report.md
│
└── README.md
```

## How to Run the Application

### 1. Start the Backend

Open PowerShell:

```powershell
cd "D:\SmartCare AI QA\application\backend"
python -m uvicorn main:app --reload
```

Backend API:
http://127.0.0.1:8000

API Documentation:
http://127.0.0.1:8000/docs

### 2. Start the Frontend

Open another PowerShell window:

```powershell
cd "D:\SmartCare AI QA\application\frontend"
python -m streamlit run app.py
```

Frontend:
http://localhost:8501

## Testing Performed

| Testing Area | Coverage |
|---|---|
| UI Testing | Employee details, leave requests, input validation |
| API Testing | GET and POST endpoints, positive and negative scenarios |
| Chatbot Testing | HR policy responses and unsupported questions |
| Defect Testing | Defect identification, fixing and retesting |


