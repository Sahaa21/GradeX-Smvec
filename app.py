import streamlit as st
import json
from PyPDF2 import PdfReader

# MODULE IMPORTS
from auth import render_login, trigger_logout
from utils import safe_ask_ai, normalize_courses, clean_and_parse_json
import feat_dashboard, feat_planner, feat_clock, feat_placement, feat_notes, feat_wellness, feat_chat

# --- CONFIG ---
st.set_page_config(page_title="GradeX | AI Degree Optimizer", page_icon="🎓", layout="wide")
st.markdown("<style>.stButton>button { width: 100%; border-radius: 8px; }</style>", unsafe_allow_html=True)

# --- STATE INITIALIZATION ---
keys = ['authenticated', 'courses', 'raw_text', 'chat_history', 'tasks', 'user_name']
for k in keys:
    if k not in st.session_state: 
        st.session_state[k] = [] if k in ['courses','chat_history','tasks'] else ""
if 'authenticated' not in st.session_state: st.session_state['authenticated'] = False

# --- MAIN APP FLOW ---
if not st.session_state['authenticated']:
    render_login()
else:
    # We pass 'True' as a dummy variable. 
    # utils.py will ignore this and use your Hardcoded Keys instead.
    dummy_llm = True 
    
# --- SIDEBAR ---
    with st.sidebar:
        st.title("🎓 GradeX")
        st.caption(f"👤 {st.session_state.get('user_name', 'User')}")
        
        # --- SMART KEY SYSTEM ---
        # 1. Try to use keys from utils.py
        from utils import API_KEYS
        # Check if the keys are real (not placeholders)
        valid_hardcoded_key = len(API_KEYS) > 0 and "AIza" in API_KEYS[0]
        
        api_key = None
        if valid_hardcoded_key:
            st.success("✅ System API Key Active")
            dummy_llm = True # Signal to use hardcoded keys
        else:
            # 2. If no hardcoded key, show Input Box for Judges
            st.warning("⚠️ No System Key Found")
            api_key = st.text_input("Enter Google API Key", type="password")
            if api_key:
                # OVERRIDE: We need to tell utils.py to use this specific key
                # (Note: This requires a tiny tweak to utils.py, see below)
                dummy_llm = api_key 
            else:
                dummy_llm = None
        
        lang = st.selectbox("Language", ["English", "Tamil", "Hindi"])
        # ... rest of your sidebar code ...
        
        st.divider()
        pdf_files = st.file_uploader("Upload Syllabus PDF", accept_multiple_files=True)
        
        if st.button("🚀 Ingest Curriculum"):
            if pdf_files:
                with st.status("Processing PDF..."):
                    try:
                        text = ""
                        for pdf in pdf_files:
                            text += PdfReader(pdf).pages[0].extract_text()
                            for p in PdfReader(pdf).pages[1:]: text += p.extract_text()
                        st.session_state['raw_text'] = text
                        
                        # Call AI using the Rotator in utils.py
                        prompt = f"Extract courses to JSON list (keys: course_code, course_name, credits, semester). Text: {text[:30000]} RETURN RAW JSON."
                        res = safe_ask_ai(dummy_llm, prompt)
                        
                        data = clean_and_parse_json(res)
                        if data:
                            st.session_state['courses'] = normalize_courses(data)
                            st.rerun()
                        else:
                            st.warning("⚠️ AI busy. Loading Demo Data.")
                            st.session_state['courses'] = [{"course_code":"CS101","course_name":"Demo Python","credits":4,"semester":"I"}]
                            st.rerun()
                    except Exception as e: st.error(str(e))
        
        st.divider()
        st.subheader("✅ To-Do")
        if t := st.text_input("New Task"):
            if st.button("Add"): st.session_state['tasks'].append(t); st.rerun()
        for t in st.session_state['tasks']: st.write(f"- {t}")
        
        st.divider()
        if st.button("🚪 Logout", type="primary"): trigger_logout()

    # --- MAIN FEATURES TABS ---
    if st.session_state['courses']:
        tabs = st.tabs(["📊 Data", "📅 Plan", "⏰ Time", "🎓 Career", "📝 Notes", "🧘 Wellness", "💬 Chat"])
        
        # We pass 'dummy_llm' to every feature.
        # They will pass it to 'utils.safe_ask_ai', which handles the keys.
        with tabs[0]: feat_dashboard.render_dashboard()
        with tabs[1]: feat_planner.render_planner(dummy_llm)
        with tabs[2]: feat_clock.render_clock()
        with tabs[3]: feat_placement.render_placement(dummy_llm)
        with tabs[4]: feat_notes.render_notes(dummy_llm, lang)
        with tabs[5]: feat_wellness.render_wellness(dummy_llm)
        with tabs[6]: feat_chat.render_chat(dummy_llm)
    else:
        st.info("👈 Please Upload PDF & Click 'Ingest Curriculum' to Start!")