import streamlit as st
from components.cards import course_card

def scroll_section(title, data):
    st.markdown(f"<h3>{title}</h3>", unsafe_allow_html=True)

    st.markdown('<div class="scroll">', unsafe_allow_html=True)

    for _, row in data.iterrows():
        course_card(row)

    st.markdown('</div>', unsafe_allow_html=True)