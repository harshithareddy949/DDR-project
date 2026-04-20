import streamlit as st

def course_card(row):
    st.markdown(f"""
    <div class="card">
        <h4>{row['course_title']}</h4>
        <p>📚 {row['subject']}</p>
        <p>⭐ {round(row['Rating'],2)}</p>
        <p>👥 {int(row['num_subscribers'])}</p>
        <a href="{row['url']}" target="_blank">🔗 View Course</a>
    </div>
    """, unsafe_allow_html=True)