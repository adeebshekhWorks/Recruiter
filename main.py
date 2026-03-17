import streamlit as st
import requests

WEBHOOK_URL = "http://localhost:5678/webhook-test/625054c8-6f80-40a9-be05-de98cc7f4b28"

# ---------------- Sidebar ----------------
st.sidebar.title("🔎 Recruitment Aid")

st.sidebar.markdown("""
### About this tool

This tool helps you **discover professionals on LinkedIn** based on your requirements.

The workflow works as follows:

1. Enter **keywords**, **location**, and **result limit**
2. The request is sent to an **automation workflow**
3. LinkedIn profiles are collected
4. Profiles with **Open to Work information** are extracted
5. The results are stored in **Google Sheets**

This helps recruiters or founders quickly **build targeted candidate lists**.
""")



# ---------------- Main Page ----------------

st.title("LinkedIn Professional Finder")

st.markdown("> Search professionals based on role and location")

with st.form("job_form"):

    keywords = st.text_input("Keywords")
    location = st.text_input("Location")
    limit = st.number_input("Number of profiles", min_value=1, max_value=100)

    submit = st.form_submit_button("Search")

    if submit:

        payload = {
            "keywords": keywords,
            "location": location,
            "limit": limit
        }

        response = requests.post(WEBHOOK_URL, json=payload)

        if response.status_code == 200:
            st.success("Search request sent successfully!")
        else:
            st.error("Workflow execution failed.")

st.markdown("> Google Sheets : https://docs.google.com/spreadsheets/d/1LDcJ3p27Fk4b5UPAtAz4XkNGAEPlUupsnWb0nGqambo/edit?usp=sharing")