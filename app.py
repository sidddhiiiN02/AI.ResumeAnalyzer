import streamlit as st
import auth
import matplotlib.pyplot as plt

from resume_parser import extract_text, extract_skills_section
from model import match_resume

# ---------------- SETUP ----------------
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

auth.create_table()

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# ---------------- TITLE ----------------
st.markdown("<h1 style='text-align:center;color:#00FFAA;'>🚀 AI Resume Analyzer</h1>", unsafe_allow_html=True)

# ---------------- MENU ----------------
menu = ["Login", "Sign Up", "Forgot Password"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------------- LOGIN ----------------
if choice == "Login":

    st.subheader("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type='password')

    if st.button("Login"):
        if auth.login_user(username, password):
            st.session_state["logged_in"] = True
            st.success("Login Successful ✅")
        else:
            st.error("Invalid Credentials ❌")

# ---------------- SIGN UP ----------------
elif choice == "Sign Up":

    st.subheader("🆕 Create Account")

    new_user = st.text_input("Username")
    new_pass = st.text_input("Password", type='password')

    question = st.selectbox(
        "Security Question",
        [
            "What is your childhood nickname?",
            "What is your favorite food?",
            "What is your pet's name?"
        ]
    )

    answer = st.text_input("Answer")

    if st.button("Create Account"):
        auth.add_user(new_user, new_pass, question, answer)
        st.success("Account Created ✅")

# ---------------- FORGOT PASSWORD ----------------
elif choice == "Forgot Password":

    st.subheader("🔁 Reset Password")

    username = st.text_input("Enter Username")

    if st.button("Get Question"):
        q = auth.get_question(username)
        if q:
            st.session_state["reset_user"] = username
            st.session_state["question"] = q[0]
        else:
            st.error("User not found ❌")

    if "question" in st.session_state:
        st.info(st.session_state["question"])

        answer = st.text_input("Your Answer")
        new_pass = st.text_input("New Password", type="password")

        if st.button("Verify & Reset"):
            if auth.verify_answer(st.session_state["reset_user"], answer):
                auth.reset_password(st.session_state["reset_user"], new_pass)
                st.success("Password Reset Successful ✅")
            else:
                st.error("Wrong Answer ❌")

# ---------------- DASHBOARD ----------------
if st.session_state["logged_in"]:

    st.markdown("---")
    st.header("📊 Resume Analyzer Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        uploaded_file = st.file_uploader("📂 Upload Resume (PDF)", type=["pdf"])

    with col2:
        job_desc = st.text_area("📝 Enter Job Description (skills)")

    if st.button("🚀 Analyze Resume"):

        if uploaded_file and job_desc:

            # Extract text
            full_text = extract_text(uploaded_file)
            resume_text = extract_skills_section(full_text)

            st.markdown("### 🔍 Extracted Skills Section")
            st.code(resume_text[:500])

            # Model
            score, matched, job_skills, missing = match_resume(resume_text, job_desc)

            st.success("Analysis Complete ✅")

            st.markdown(f"## 🎯 Match Score: {score}%")
            st.progress(int(score))

            # Skills display
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### ✅ Matched Skills")
                if matched:
                    for skill in matched:
                        st.markdown(f"🟢 {skill}")
                else:
                    st.warning("No matching skills")

            with col2:
                st.markdown("### ❌ Missing Skills")
                if missing:
                    for skill in missing:
                        st.markdown(f"🔴 {skill}")
                else:
                    st.success("All required skills matched 🎉")

            # ---------------- PIE CHART ----------------
            import matplotlib.pyplot as plt

            matched_count = len(matched)
            missing_count = len(missing)

            # Handle edge case (no skills detected)
            if matched_count == 0 and missing_count == 0:
                    st.warning("No skills detected to visualize")
            else:
                labels = ["Matched Skills", "Missing Skills"]
                sizes = [matched_count, missing_count]

                # Remove zero values (prevents weird charts)
                filtered_labels = []
                filtered_sizes = []

                for i in range(len(sizes)):
                    if sizes[i] > 0:
                        filtered_labels.append(labels[i])
                        filtered_sizes.append(sizes[i])

                fig, ax = plt.subplots()
                ax.pie(filtered_sizes, labels=filtered_labels, autopct="%1.1f%%", startangle=90)

                ax.axis("equal")  # Makes it circular
                ax.set_title("Skill Match Distribution")

                st.pyplot(fig)

            # ---------------- FINAL MESSAGE ----------------
            st.markdown("---")
            st.markdown(
                "📢 **More further improvements? Screenshot this and ask our Expert Personalized GPT:**  \n"
                "[Click Here](https://chatgpt.com/g/g-69654c9bbb8881919755a41a7947ad14-institutementor-ai)"
            )

        else:
            st.warning("⚠️ Upload resume and enter job description")