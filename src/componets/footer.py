import streamlit as st


def footer_home():

    logo_url = r"C:\AIprojectplan\AI-Attendance-System-\src\static\apnacollege.png"

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns([3,1,2])

    with c1:
        st.markdown(
            "<p style='color:white; text-align:right;'>Created with ❤️ by</p>",
            unsafe_allow_html=True
        )

    with c2:
        st.image(logo_url, width=70)


def footer_dashboard():

    logo_url = r"C:\AIprojectplan\AI-Attendance-System-\src\static\apnacollege.png"

    c1, c2, c3 = st.columns([3,1,2])

    with c1:
        st.markdown("""
            <p style="font-weight:bold;
                      color:black;
                      text-align:right;
                      margin-top:8px;">
                Created with ❤️ by
            </p>
        """, unsafe_allow_html=True)

    with c2:
        st.image(logo_url, width=80)