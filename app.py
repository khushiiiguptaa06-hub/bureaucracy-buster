import streamlit as st
from db_utils import search_scholarships

st.title("🎓 Bureaucracy Buster")

st.write("AI-powered Scholarship Information Extraction Pipeline")

user_search = st.text_input(
    "Search for a scholarship (e.g., Engineering, Merit, SC/ST):"
)

if user_search:

    df = search_scholarships(user_search)

    if df.empty:
        st.warning("No scholarships found! Try a different keyword.")

    else:
        st.dataframe(df, use_container_width=True)