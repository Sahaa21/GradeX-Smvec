import streamlit as st
import time

# --- MOCK DATABASE ---
# Hackathon credentials. In real life, connect this to Firebase/SQL.
CREDENTIALS = {
    "student": "smvec123",
    "admin": "admin",
    "demo": "pass"
}

def render_login():
    """Renders a professional login screen with simulation."""
    c1, c2, c3 = st.columns([1, 2, 1])
    
    with c2:
        st.title("🎓 DegreeGenie")
        st.markdown("### 🔐 Secure Access Portal")
        st.write("Please sign in to access your dashboard.")
        
        with st.form("login_form"):
            user = st.text_input("Username", placeholder="e.g. student")
            pwd = st.text_input("Password", type="password")
            
            submit = st.form_submit_button("🚀 Login", use_container_width=True)
            
            if submit:
                if user in CREDENTIALS and CREDENTIALS[user] == pwd:
                    with st.spinner("🔐 Verifying credentials..."):
                        time.sleep(1.5) # Fake network delay for "authenticity"
                    
                    st.success(f"Welcome back, {user}!")
                    time.sleep(0.5)
                    st.session_state['authenticated'] = True
                    st.session_state['user_name'] = user
                    st.rerun()
                else:
                    st.error("❌ Invalid Username or Password")
        
        st.caption("💡 *Demo: student / smvec123*")

def trigger_logout():
    """Securely logs out and clears session data."""
    st.session_state['authenticated'] = False
    st.session_state['user_name'] = "Guest"
    st.session_state['courses'] = [] # Clear sensitive academic data
    st.rerun()