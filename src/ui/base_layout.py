import streamlit as st
# 1
def style_background_home():
    st.markdown("""
    <style>

        .stApp{
            background:#5865F2 !important;
        }

        # .stApp div[data-testid="stColumn"]{
        #     background-color:#E0E3FF !important;
        #     padding:2.5rem !important;
        #     border-radius:5rem !important;
        # }

    </style>
    """, unsafe_allow_html=True)
    

# 2
def style_background_daskboard():
    st.markdown("""
   <style>
              
                </style>

   """,unsafe_allow_html=True)
    

# 3
def style_base_layout():
    st.markdown("""
   <style>
                @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis&display=swap');
                @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                #MainMenu, footer, header{
                visibility:hidden;
                }

                .black_container{
                padding-top:1.5rem !important;
                }

                h1{
                font-family:'Climate Crisis',sans-serif !important;
                font-size:2rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
                }
                
                h2{
                font-family:'Climate Crisis',sans-serif !important;
                font-size:2rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
                padding-bottom:2rem !importan;
                color:black !important;
                }

                h3,h4,p{
                font-family:'Outfit',sans-serif;
                }

                button{
                background:#5865F2 !important;
                border-radius:1.5rem !important;
                color:white !important;
                padding:10px 20px !important;
                border:none !important;
                transition: transform 0.25s ease-in-out !important;
                }

                button[kind="secondary"]{
                background:#EB459E !important;
                border-radius:1.5rem !important;
                color:white !important;
                padding:10px 20px !important;
                border:none !important;
                transition: transform 0.25s ease-in-out !important;
                }

                button[kind="tertiary"]{
                background:black !important;
                border-radius:1.5rem !important;
                color:black !important;
                padding:10px 20px !important;
                border:none !important;
                transition: transform 0.25s ease-in-out !important;
                }

                button:hover{
                transform:scale(1.05);
                }

                
                </style>

   """, unsafe_allow_html=True)