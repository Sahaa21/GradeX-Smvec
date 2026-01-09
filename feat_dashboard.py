import streamlit as st
import pandas as pd

def render_dashboard():
    st.subheader("📊 Academic Dashboard")
    
    # 1. Table View
    df = pd.DataFrame(st.session_state['courses'])
    st.dataframe(df, use_container_width=True)
    
    # 2. Progress Selector
    codes = [c['course_code'] for c in st.session_state['courses']]
    sel = st.multiselect("Mark Completed Courses", codes, default=st.session_state.get('sel', []))
    st.session_state['completed'] = sel
    st.session_state['sel'] = sel
    
    # 3. Stats
    total = sum(c['credits'] for c in st.session_state['courses'])
    done = sum(c['credits'] for c in st.session_state['courses'] if c['course_code'] in sel)
    
    col1, col2 = st.columns([3, 1])
    with col1: st.progress(min(done/total, 1.0) if total > 0 else 0)
    with col2: st.caption(f"{done}/{total} Credits")