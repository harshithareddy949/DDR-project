import streamlit as st
from data_loader import load_data
from recommender import build_model, recommend
from auth import login_page, signup_page
from components.navbar import show_navbar
from components.cards import course_card
from components.sections import scroll_section

st.set_page_config(page_title="SkillSphere AI", layout="wide")

def set_background():
    st.markdown("""
    <style>

    /* FULL BACKGROUND */
    .stApp {
        background-image: 
            linear-gradient(rgba(0,0,0,0.65), rgba(0,0,0,0.65)),
            url("https://i.pinimg.com/736x/e9/eb/d7/e9ebd7199e56902f5cc8d761d1558c6b.jpg");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    </style>
    """, unsafe_allow_html=True)

# ---------------- LOAD CSS ----------------
def load_css():
    with open("styles/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# ---------------- SESSION ----------------
if "users" not in st.session_state:
    st.session_state.users = {}

if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- AUTH ----------------
if not st.session_state.logged_in:

    set_background()   # ✅ ADD BACKGROUND HERE

    # Default mode
    if "auth_mode" not in st.session_state:
        st.session_state.auth_mode = "Login"

    # Centered horizontal buttons
    col1, col2, col3 = st.columns([1,1,1])

    with col2:
        btn1, btn2 = st.columns(2)

        with btn1:
            if st.button("Login"):
                st.session_state.auth_mode = "Login"

        with btn2:
            if st.button("Sign Up"):
                st.session_state.auth_mode = "Sign Up"

    # Load correct page
    if st.session_state.auth_mode == "Login":
        login_page()
    else:
        signup_page()

    st.stop()

# ✅ NOW SAFE TO USE NAVBAR
show_navbar(st.session_state.current_user)

# ---------------- LOAD DATA ----------------
df = load_data()
tfidf, matrix = build_model(df)   # ✅ FIXED (removed embeddings)

# ---------------- HEADER ----------------
st.markdown(f"""
<div class="header">
    <h1>🎓 SkillSphere AI</h1>
    <p>AI-powered course recommendation platform</p>
</div>
""", unsafe_allow_html=True)

st.write(f"Welcome, {st.session_state.current_user} 👋")

# ---------------- SEARCH ----------------
search = st.text_input("🔍 Search courses, skills, topics...")

# ---------------- CATEGORIES ----------------
st.subheader("📚 Categories")

categories = [
    "All",
    "Business",
    "Finance & Accounting",
    "IT & Software",
    "Development",
    "Design",
    "Marketing",
    "Personal Development"
]

selected_category = st.selectbox("Choose Category", categories)

if selected_category != "All" and selected_category in df["subject"].unique():
    df_filtered = df[df["subject"] == selected_category]
else:
    df_filtered = df

# ---------------- SEARCH RESULTS ----------------
if search:
    results = df_filtered[df_filtered["features"].str.contains(search.lower(), na=False)]

    if results.empty:
        st.warning("No match found → Showing AI recommendations 👇")
        results = recommend(search, df, tfidf, matrix)   # ✅ FIXED

    st.subheader("🔎 Results")
    scroll_section("Results", results.head(6))   # ✅ USING COMPONENT

# ---------------- TRENDING ----------------
st.subheader("🔥 Trending Courses")

trending = df.sort_values("num_subscribers", ascending=False).head(6)

cols = st.columns(3)  # 3 cards per row

for i, (_, row) in enumerate(trending.iterrows()):
    with cols[i % 3]:
        course_card(row)

# ---------------- AI RECOMMENDER ----------------
# ---------------- AI RECOMMENDER ----------------
st.subheader("🤖 AI Skill-Based Recommendations")

skill = st.text_input("Enter a skill (python, ai, marketing...)")

if st.button("Get Recommendations", key="ai_btn"):
    with st.spinner("Analyzing best courses..."):
        results = recommend(skill, df, tfidf, matrix)

    st.subheader("🎯 Recommended Courses")

    # ✅ GRID LAYOUT
    for i in range(0, len(results), 3):
        cols = st.columns(3)

        for j in range(3):
            if i + j < len(results):
                row = results.iloc[i + j]

                with cols[j]:
                    course_card(row)

                    # ✅ SAVE BUTTON INSIDE CARD COLUMN
                    if st.button("❤️ Save", key=f"save_{i+j}"):
                        st.session_state.wishlist.append(row['course_title'])

# ---------------- WISHLIST ----------------
st.subheader("❤️ My Wishlist")

if st.session_state.wishlist:
    for item in st.session_state.wishlist:
        st.write("•", item)
else:
    st.write("No saved courses yet.")