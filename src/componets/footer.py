import streamlit as st


def footer_home():
    logo_url = r"C:\AIprojectplan\AI-Attendance-System-\src\static\apnacollege.png"

    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown("""
            <p style="font-weight:bold; color:white; text-align:right; margin-top:10px;">
                Created with ❤️ by
            </p>
        """, unsafe_allow_html=True)

    with col2:
        st.image(logo_url, width=80)