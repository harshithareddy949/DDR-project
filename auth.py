import streamlit as st
import hashlib

# ---------------- HASH ----------------
def hash_password(p):
    return hashlib.sha256(p.encode()).hexdigest()

# ---------------- STYLE ----------------
def auth_style():
    st.markdown("""
    <style>
    /* CARD */
    .auth-card {
        width: 420px;
        padding: 35px;
        border-radius: 18px;

        background: rgba(20, 20, 30, 0.75);
        backdrop-filter: blur(18px);
        box-shadow: 0 0 40px rgba(0,0,0,0.6);
        text-align: center;

        animation: fadeIn 0.5s ease-in-out;
    }

    /* HEADER */
    .welcome {
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.15);
        padding: 14px;
        border-radius: 10px;
        margin-bottom: 20px;
        color: white;
    }

    /* INPUT */
    .stTextInput input, .stDateInput input {
        border-radius: 10px;
        height: 45px;
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.2);
        color: white;
    }

    /* BUTTON */
    .stButton>button {
        width: 100%;
        height: 45px;
        border-radius: 10px;
        background: #1f2937;
        border: 1px solid rgba(255,255,255,0.2);
        color: white;
        font-weight: 600;
        margin-top: 10px;
        transition: 0.3s;
    }

    .stButton>button:hover {
        background: #374151;
        transform: scale(1.02);
    }

    /* ANIMATION */
    @keyframes fadeIn {
        from {opacity: 0; transform: translateY(20px);}
        to {opacity: 1; transform: translateY(0);}
    }

    </style>
    """, unsafe_allow_html=True)


# ---------------- LOGIN ----------------
def login_page():
    auth_style()

    st.markdown('<div class="auth-card">', unsafe_allow_html=True)

    st.markdown("""
    <div class="welcome">
        <b>Welcome Back 👋</b><br>
        <small>Login to continue</small>
    </div>
    """, unsafe_allow_html=True)

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login", key="login_btn"):
        if user in st.session_state.users and st.session_state.users[user]["password"] == hash_password(pwd):
            st.session_state.logged_in = True
            st.session_state.current_user = user
            st.rerun()
        else:
            st.error("Invalid credentials")

    st.markdown('</div>', unsafe_allow_html=True)


# ---------------- SIGNUP ----------------
def signup_page():
    auth_style()

    st.markdown('<div class="auth-card">', unsafe_allow_html=True)

    st.markdown("""
    <div class="welcome">
        <b>Create Account 🚀</b><br>
        <small>Join SkillSphere</small>
    </div>
    """, unsafe_allow_html=True)

    user = st.text_input("Username")
    email = st.text_input("Email")
    dob = st.date_input("Date of Birth")
    pwd = st.text_input("Password", type="password")

    if st.button("Create Account", key="signup_btn"):
        if user.strip() == "" or email.strip() == "" or pwd.strip() == "":
            st.error("Fill all fields")
        elif user in st.session_state.users:
            st.error("User already exists")
        else:
            st.session_state.users[user] = {
                "password": hash_password(pwd),
                "email": email,
                "dob": str(dob)
            }
            st.success("Account created successfully 🎉")

    st.markdown('</div>', unsafe_allow_html=True)