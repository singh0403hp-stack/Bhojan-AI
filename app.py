
import streamlit as st
from Auth import AuthManager
from calorie_counter import User

st.set_page_config(
    page_title="BhojanAI - Login",
    page_icon="🍽️",
    layout="wide"
)

auth = AuthManager()

# Initialize session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "Name" not in st.session_state:
    st.session_state.Name = None

if "username" not in st.session_state:
    st.session_state.username = None

# Redirect already logged-in users
if st.session_state.logged_in:
    st.switch_page("pages/Food_Detection.py")
    st.stop()

# Login UI
st.title("🍽️ BhojanAI")
st.subheader("Your Indian Food Calorie Tracker")
st.write("Login or create an account to continue.")

tab1, tab2 = st.tabs(["Login", "Register"])

with tab1:
    st.subheader("Welcome Back")

    username = st.text_input("Username", key="login_user")
    password = st.text_input(
        "Password",
        type="password",
        key="login_pass"
    )

    if st.button("Login", use_container_width=True):

        if not username or not password:
            st.error("Please enter username and password.")

        elif auth.login(username, password):
            user = User(username)

            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.Name = user.get_name()

            st.success("Login successful!")
            st.switch_page("pages/Food_Detection.py")

        else:
            st.error("Invalid username or password.")

with tab2:
    st.subheader("Create Your Account")

    reg_username = st.text_input("Username", key="reg_name")
    reg_password = st.text_input(
        "Password",
        type="password",
        key="reg_pass"
    )
    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        key="confirm_pass"
    )

    st.markdown("### Profile Details")

    name = st.text_input("Full Name", key="profile_name")

    age = st.number_input(
        "Age",
        min_value=10,
        max_value=100,
        value=20
    )

    gender = st.selectbox(
        "Gender",
        ("Male", "Female")
    )

    weight = st.number_input(
        "Weight (kg)",
        min_value=30.0,
        max_value=200.0,
        value=60.0
    )

    height = st.number_input(
        "Height (cm)",
        min_value=120.0,
        max_value=220.0,
        value=170.0
    )

    activity = st.selectbox(
        "Activity Level",
        ("sedentary", "light", "moderate", "active")
    )

    if st.button("Register", use_container_width=True):

        if not reg_username or not reg_password or not name:
            st.error("Please fill all required fields.")

        elif reg_password != confirm_password:
            st.error("Passwords do not match.")

        else:
            if auth.register(reg_username, reg_password):

                user = User(reg_username)

                user.add_profile_details(
                    name,
                    age,
                    gender,
                    weight,
                    height,
                    activity
                )

                st.session_state.logged_in = True
                st.session_state.username = reg_username
                st.session_state.Name = user.get_name()

                st.success("Account created successfully!")
                st.switch_page("pages/Food_Detection.py")

            else:
                st.error("Username already exists.")
