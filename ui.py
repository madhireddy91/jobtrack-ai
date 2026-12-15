import requests
import streamlit as st

st.set_page_config(layout="wide")

API = "http://127.0.0.1:8000"
STATUSES = ["Saved", "Applied", "Interview", "Rejected", "Offer"]

st.title("JobTrack AI")

with st.expander("Add application", expanded=False):
    with st.form("add_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        company = col1.text_input("Company *")
        role = col2.text_input("Role *")
        location = col1.text_input("Location")
        url = col2.text_input("Job link")
        applied_date = col1.date_input("Applied date")
        status = col2.selectbox("Status", STATUSES)
        cv_version = col1.text_input("CV version (e.g. cv-ai-v3)")
        skills = col2.text_input("Skills (comma separated)")
        job_description = st.text_area("Full job description", height=250)
        notes = st.text_area("Notes", height=80)
        submitted = st.form_submit_button("Save")

    if submitted:
        if not company or not role:
            st.error("Company and role are required.")
        else:
            payload = {
                "company": company,
                "role": role,
                "location": location or None,
                "url": url or None,
                "applied_date": str(applied_date),
                "status": status,
                "cv_version": cv_version or None,
                "skills": skills or None,
                "job_description": job_description or None,
                "notes": notes or None,
            }
            response = requests.post(f"{API}/applications", json=payload)
            if response.ok:
                st.success("Saved!")
            else:
                st.error(response.text)

rows = requests.get(f"{API}/applications").json()

if rows:
    st.dataframe(
        rows,
        column_order=[
            "id",
            "company",
            "role",
            "location",
            "url",
            "applied_date",
            "cv_version",
            "skills",
            "years_required",
            "german_level",
            "status",
        ],
        use_container_width=True,
        hide_index=True,
    )
else:
    st.info("No applications yet.")
