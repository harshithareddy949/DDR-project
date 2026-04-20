import streamlit as st

def show_navbar(user):
    st.markdown(f"""
    <div class="navbar">
        <div><b>🎓 SkillSphere</b></div>
        <div>👤 {user}</div>
    </div>
    """, unsafe_allow_html=True)