
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="SmartCare",
    page_icon="🏢",
    layout="wide"
)

st.title("SmartCare – Employee Support Assistant")
st.write("Welcome! Manage your employee support requests here.")

employee_id = st.text_input("Enter Employee ID", "EMP001")

if st.button("View Employee Details"):

    if not employee_id.strip():
        st.warning("Please enter Employee ID")

    else:
        try:
            response = requests.get(
                f"{API_URL}/employees/{employee_id.strip()}"
            )

            if response.status_code == 200:
                employee = response.json()

                if isinstance(employee, dict):
                    st.success("Employee details found")
                    st.subheader(employee["name"])
                    st.write("Department:", employee["department"])
                    st.metric("Annual Leave Balance", employee["annual_leaves"])
                    st.metric("Sick Leave Balance", employee["sick_leaves"])    
                else:
                    st.error("Invalid employee response")

            else:
                st.error("Employee not found")

        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to SmartCare API.")


st.divider()

st.subheader("Apply for Leave")

leave_type = st.selectbox(
    "Leave Type",
    ["Annual", "Sick"]
)

days = st.number_input(
    "Number of Days",
    min_value=1,
    max_value=20,
    value=1
)

if st.button("Submit Leave Request"):
    if not employee_id.strip():
        st.warning("Please enter Employee ID")
    else:
        try:
            response = requests.post(
                f"{API_URL}/leave-requests",
                json={
                    "employee_id": employee_id.strip(),
                    "leave_type": leave_type,
                    "days": days
                }
            )

            if response.status_code == 200:
                result = response.json()
                st.success(result["message"])

                if leave_type == "Annual":
                    st.metric(
                        "Remaining Annual Leaves",
                        result["remaining_leaves"]
                    )
                else:
                    st.metric(
                        "Remaining Sick Leaves",
                        result["remaining_leaves"]
                    )
            else:
                st.error(response.json()["detail"])

        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to SmartCare API.")

st.divider()
st.subheader("HR Chatbot")

question = st.text_input("Ask an HR question")

if st.button("Ask"):
    if question.strip():
        response = requests.post(
            f"{API_URL}/chat",
            json={"question": question}
        )

        if response.status_code == 200:
            st.info(response.json()["answer"])