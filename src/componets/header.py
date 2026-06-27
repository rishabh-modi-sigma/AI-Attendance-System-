import streamlit as st

def header_home():
    logo_url = r"C:\AIprojectplan\AI-Attendance-System-\src\static\app_logo.png"

    col1, col2, col3 = st.columns([3,2,3])

    with col2:
        st.image(logo_url, width=120)

    st.markdown("""
        <h1 style='text-align:center; color:#E0E3FF'>
        SNAP <br> Class
        </h1>
    """, unsafe_allow_html=True)