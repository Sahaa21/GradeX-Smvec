import streamlit as st
from utils import safe_ask_ai

def render_notes(llm, lang):
    st.header("📝 Smart Notes")
    topic = st.text_input("Enter Topic/Unit Name")
    
    if st.button("Generate Notes"):
        with st.spinner("Analyzing Syllabus..."):
            p = f"Generate notes for '{topic}' based on: {st.session_state['raw_text'][:30000]}. Language: {lang}"
            st.markdown(safe_ask_ai(llm, p))