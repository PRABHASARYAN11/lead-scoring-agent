import streamlit as st
import pandas as pd

st.title("3D In-vitro Leads Ranking Demo")

df = pd.read_csv("ranked_leads.csv", encoding="utf-8")

st.subheader("Raw columns in CSV")
st.write(list(df.columns))

rename_map = {
    "rank": "Rank",
    "probability_score": "Probability",
    "name": "Name",
    "title": "Title",
    "company": "Company",
    "person_location": "Location",
    "company_hq": "HQ",
    "email": "Email",
    "linkedin_url": "LinkedIn",
}

df_display = df.rename(columns=rename_map)

search_cols = [c for c in ["Name", "Title", "Company", "Location", "HQ"] if c in df_display.columns]

query = st.text_input("Search by location, title, company, etc.")

filtered = df_display.copy()
if query and search_cols:
    q = query.lower()
    mask = False
    for c in search_cols:
        mask = mask | df_display[c].astype(str).str.lower().str.contains(q)
    filtered = df_display[mask]

desired_cols = ["Rank", "Probability", "Name", "Title", "Company",
                "Location", "HQ", "Email", "LinkedIn"]
cols_to_show = [c for c in desired_cols if c in filtered.columns]

st.subheader("Leads table")
st.dataframe(filtered[cols_to_show])

st.write("Download filtered leads as CSV:")
st.download_button(
    label="Download CSV",
    data=filtered[cols_to_show].to_csv(index=False),
    file_name="ranked_leads_filtered.csv",
    mime="text/csv",
)
