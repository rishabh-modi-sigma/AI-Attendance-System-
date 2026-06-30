import streamlit as st
from src.componets.header import header_home
from src.ui.base_layout import style_base_layout, style_background_home
from src.componets.footer import footer_home


def home_screen():
    header_home()
    style_background_home()
    style_base_layout()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.header("I'm Student")
        st.image(
            r"C:\AIprojectplan\AI-Attendance-System-\src\static\student.png",
            width=120
        )

        if st.button("Student portal", type="primary"):
            st.session_state["login_type"] = "student"
            st.rerun()


    with col2:
        st.header("I'm teacher")
        st.image(
            r"C:\AIprojectplan\AI-Attendance-System-\src\static\teacher.png",
            width=180
        )

        if st.button("Teacher portal", type="primary"):
            st.session_state["login_type"] = "teacher"
            st.rerun()


    footer_home()