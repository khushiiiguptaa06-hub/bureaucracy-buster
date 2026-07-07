import streamlit as st
from db_utils import search_scholarships



st.set_page_config(
    page_title="Bureaucracy Buster",
    page_icon="🎓",
    layout="wide"
)



st.markdown("""
<style>

.stApp{
    background:#252132;
}

.block-container{
    max-width:1100px;
    padding-top:2rem;
}

#MainMenu{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

header{
    visibility:hidden;
}

/* Search Box */

.stTextInput input{
    background:#302B40 !important;
    color:#FFFFFF !important;
    border:1px solid #B989C9 !important;
    border-radius:14px !important;
    padding:14px !important;
    font-size:17px !important;
}

.stTextInput input:focus{
    border:1px solid #D8B4E2 !important;
    box-shadow:none !important;
}

/* Result Card */

.result-card{
    background:#302B40;
    border:1px solid #47405A;
    border-radius:18px;
    padding:25px;
    margin-bottom:18px;
}

.result-title{
    font-size:26px;
    color:#F6F4F8;
    font-weight:700;
    margin-bottom:18px;
}

.result-text{
    color:#D6D2DD;
    font-size:16px;
    margin-bottom:12px;
}

.apply-button{
    display:inline-block;
    margin-top:18px;
    padding:10px 18px;
    border-radius:10px;
    background:#B989C9;
    color:white !important;
    text-decoration:none;
    font-weight:600;
}

.apply-button:hover{
    background:#A66FB7;
}

</style>
""", unsafe_allow_html=True)



st.markdown("""
<div style="text-align:center;padding:25px 0 35px 0;">

<h1 style="
font-size:56px;
color:#F6F4F8;
margin-bottom:10px;
font-weight:700;
">

Bureaucracy Buster

</h1>

<p style="
font-size:26px;
color:#C38DCE;
margin-bottom:14px;
">

Find Scholarships Faster with AI

</p>

<p style="
font-size:18px;
color:#D0CBD8;
">

Search scholarships by name, eligibility, or category using AI-powered document extraction.

</p>

</div>
""", unsafe_allow_html=True)



st.markdown("### Search Scholarships")

user_search = st.text_input(
    "",
    placeholder="Search by scholarship name, eligibility, or category..."
)



if user_search:

    df = search_scholarships(user_search)

    if df.empty:

        st.info("""
No matching scholarships were found.

Try searching with:

• ICCR

• Merit

• Foreign

• Engineering
""")

    else:

        st.markdown("## Matching Scholarships")

        for _, row in df.iterrows():

            scholarship_name = row["scholarship_name"] or "Not Available"
            eligibility = row["eligibility_criteria"] or "Not Available"
            deadline = row["deadline"] or "Not Available"
            award = row["award_amount"] or "Not Available"

            link = row["application_link"]

            if link:
                button = f"""
                <a href="{link}" class="apply-button" target="_blank">
                View Details →
                </a>
                """
            else:
                button = """
                <span class="apply-button" style="opacity:0.6;cursor:not-allowed;">
                Link Unavailable
                </span>
                """

            st.markdown(f"""
            <div class="result-card">

            <div class="result-title">
            {scholarship_name}
            </div>

            <div class="result-text">
            <b>Eligibility</b><br>
            {eligibility}
            </div>

            <div class="result-text">
            <b>Deadline</b><br>
            {deadline}
            </div>

            <div class="result-text">
            <b>Award</b><br>
            {award}
            </div>

            {button}

            </div>
            """, unsafe_allow_html=True)

st.markdown("---")

st.caption(
    "Bureaucracy Buster • AI-powered scholarship discovery using Groq, SQLite and Streamlit."
)