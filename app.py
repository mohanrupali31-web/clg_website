import streamlit as st
import sqlite3
import re
from datetime import datetime

# ---------------- DATABASE ----------------
conn = sqlite3.connect("college_users.db", check_same_thread=False)
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users(
    name TEXT,
    email TEXT UNIQUE,
    phone TEXT,
    date TEXT
)
""")
conn.commit()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="CKT College Chatbot", layout="centered")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #1e3c72, #2a5298);
}
.main {
    background-color: #ffffff10;
    padding: 30px;
    border-radius: 15px;
}
div.stButton > button {
    background-color: #1e3c72;
    color: white;
    font-weight: bold;
    border-radius: 10px;
    height: 45px;
    width: 100%;
}
div.stButton > button:hover {
    background-color: #2a5298;
    color: white;
}
input {
    border-radius: 8px !important;
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "user_saved" not in st.session_state:
    st.session_state.user_saved = False

# ---------------- LOGIN PAGE ----------------
if not st.session_state.user_saved:

    st.markdown("<h1 style='text-align:center; color:white;'>🎓 Changu Kana Thakur College</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center; color:white;'>Student Login Portal</h3>", unsafe_allow_html=True)

    with st.form("login_form"):

        name = st.text_input("👤 Full Name")
        email = st.text_input("📧 Email")
        phone = st.text_input("📱 Phone Number")

        submit = st.form_submit_button("Login")

        if submit:

            # ---------------- VALIDATIONS ----------------
            name_pattern = r"^[A-Za-z ]{3,}$"
            gmail_pattern = r"^[a-zA-Z0-9._%+-]+@gmail\.com$"
            phone_pattern = r"^[0-9]{10}$"

            if not re.match(name_pattern, name.strip()):
                st.error("Full Name must contain only letters (min 3 characters)")

            elif not re.match(gmail_pattern, email.strip()):
                st.error("Only valid @gmail.com email allowed")

            elif not re.match(phone_pattern, phone.strip()):
                st.error("Phone number must be exactly 10 digits")

            else:
                # --------- CHECK DUPLICATE EMAIL ----------
                existing_user = c.execute(
                    "SELECT * FROM users WHERE email=?",
                    (email,)
                ).fetchone()

                if existing_user:
                    st.error("This email is already registered ❌")

                else:
                    c.execute("INSERT INTO users VALUES (?,?,?,?)",
                              (name, email, phone, str(datetime.now())))
                    conn.commit()

                    st.session_state.user_saved = True
                    st.success("Login Successful ✅")

# ---------------- AFTER LOGIN ----------------
if st.session_state.user_saved:

    st.success("Welcome! Click below to continue to the College Chatbot Website.")

    st.link_button(
        "Go to College Chatbot Website",
        "https://mohanrupali31-web.github.io/college_chatbot/"
    )

    if st.button("Logout"):
        st.session_state.user_saved = False
        st.rerun()

# ---------------- ADMIN PANEL ----------------
st.sidebar.title("Admin Panel")

if st.sidebar.checkbox("Show All Users"):

    st.sidebar.subheader("Registered Users")

    users = c.execute("SELECT * FROM users").fetchall()

    if users:
        st.sidebar.dataframe(users)   # Table format
    else:
        st.sidebar.write("No users found.")