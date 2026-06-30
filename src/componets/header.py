import streamlit as st
import base64


import streamlit as st


def header_home():

    logo_url = r"C:\AIprojectplan\AI-Attendance-System-\src\static\app_logo.png"

    # 3 columns for center image
    col1, col2, col3 = st.columns([4, 2, 3])

    with col2:
        st.image(logo_url, width=100)

    # Heading image ke niche center me
    st.markdown("""
        <h1 style="
            text-align:center;
            color:#E0E3FF;
            margin-top:10px;">
            SNAP<br>CLASS
        </h1>
    """, unsafe_allow_html=True)


import streamlit as st


import streamlit as st


def header_dashboard():

    logo_url = r"C:\AIprojectplan\AI-Attendance-System-\src\static\app_logo.png"

    # 3 columns for full center layout
    col1, col2, col3 = st.columns([2, 4, 2])

    with col2:

        img_col, text_col = st.columns([1, 2])

        with img_col:
            st.image(logo_url, width=85)

        with text_col:
            st.markdown("""
                <h2 style="
                    text-align:left;
                    color:#5865F2;
                    margin-top:12px;
                    margin-bottom:0px;">
                    SNAP<br>CLASS
                </h2>
            """, unsafe_allow_html=True)