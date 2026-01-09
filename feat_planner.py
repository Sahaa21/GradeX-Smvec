import streamlit as st
import json
from utils import safe_ask_ai

def render_planner(llm):
    st.header("⚔️ Scenario Simulator")
    c1, c2 = st.columns(2)
    s1 = c1.selectbox("Strategy A", ["Balanced", "Aggressive"])
    s2 = c2.selectbox("Strategy B", ["Relaxed", "Aggressive"], index=1)
    
    if st.button("Generate Comparison"):
        with st.spinner("Simulating Futures..."):
            prompt = f"""
            Generate 2 schedules (keys: plan_a, plan_b) for {s1} vs {s2}. 
            Data: {json.dumps({'all': st.session_state['courses'], 'done': st.session_state['completed']})}
            RETURN JSON ONLY.
            """
            res = safe_ask_ai(llm, prompt)
            try:
                clean = res.replace("```json","").replace("```","").strip()
                data = json.loads(clean)
                
                cA, cB = st.columns(2)
                with cA: 
                    st.success(f"Plan A: {s1}")
                    st.write(data['plan_a'])
                with cB: 
                    st.info(f"Plan B: {s2}")
                    st.write(data['plan_b'])
            except: 
                st.error("AI output format error. Please try again.")