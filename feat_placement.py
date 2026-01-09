import streamlit as st
import json
from utils import safe_ask_ai

# --- MOCK JSON DATA (To simulate reading from a file) ---
# In a real app, you would load this via: json.load(open('placement_data.json'))
PLACEMENT_DB = {
    "aptitude": {
        "topics": ["Quantitative Ability", "Logical Reasoning", "Verbal Ability", "Data Interpretation"],
        "tips": ["Focus on speed and accuracy.", "Learn shortcut formulas for Time & Work."]
    },
    "gd": {
        "topics": ["AI vs Human Jobs", "Crypto: Boon or Bane", "Impact of 5G", "Work from Home vs Office"],
        "tips": ["Don't be aggressive.", "Summarize points at the end.", "Listen to others."]
    },
    "hr": {
        "questions": ["Tell me about yourself.", "What are your weaknesses?", "Why should we hire you?", "Where do you see yourself in 5 years?"],
        "tips": ["Be honest.", "Use the STAR method (Situation, Task, Action, Result)."]
    }
}

def render_placement(llm):
    st.header("🎓 Placement Corner")
    st.caption("AI-Powered Career Preparation Suite")
    
    t1, t2, t3 = st.tabs(["📝 Aptitude Trainer", "🗣️ Group Discussion", "👔 HR Interview Bot"])
    
    # --- TAB 1: APTITUDE ---
    with t1:
        st.subheader("Math & Logic Drill")
        topic = st.selectbox("Select Topic", PLACEMENT_DB["aptitude"]["topics"])
        
        if st.button("Generate Question"):
            with st.spinner(f"Creating {topic} question..."):
                q = safe_ask_ai(llm, f"Generate a tricky multiple-choice question for '{topic}' suitable for college placements. 4 options. Do NOT show answer yet.")
                st.session_state['apt_q'] = q
                st.session_state['apt_ans_shown'] = False
        
        if st.session_state.get('apt_q'):
            st.markdown(st.session_state['apt_q'])
            if st.button("Show Solution"):
                ans = safe_ask_ai(llm, f"Solve this question step-by-step: {st.session_state['apt_q']}")
                st.success(ans)

    # --- TAB 2: GROUP DISCUSSION ---
    with t2:
        st.subheader("🗣️ GD Simulator")
        
        # 1. Topic Gen
        if st.button("Give me a Trending GD Topic"):
            topic = safe_ask_ai(llm, "Give me a controversial or trending Group Discussion topic for engineering students.")
            st.session_state['gd_topic'] = topic
        
        if st.session_state.get('gd_topic'):
            st.info(f"**Topic:** {st.session_state['gd_topic']}")
            
            # 2. User Input
            user_points = st.text_area("Type your argument/points for this topic:")
            
            if st.button("Evaluate My Points"):
                if user_points:
                    with st.spinner("AI Judge is analyzing..."):
                        feedback = safe_ask_ai(llm, f"Topic: {st.session_state['gd_topic']}. Student Argument: '{user_points}'. Rate this on 1-10. Give 2 strengths and 1 area of improvement for a GD setting.")
                        st.markdown(feedback)

    # --- TAB 3: HR INTERVIEW ---
    with t3:
        st.subheader("👔 AI Mock Interviewer")
        
        q_type = st.selectbox("Question Type", ["Introductory", "Behavioral", "Technical"])
        
        if st.button("Ask me a Question"):
            q = safe_ask_ai(llm, f"Act as a strict HR manager. Ask a hard {q_type} interview question.")
            st.session_state['hr_q'] = q
        
        if st.session_state.get('hr_q'):
            st.chat_message("assistant").write(st.session_state['hr_q'])
            
            ans = st.text_area("Your Answer:")
            
            if st.button("Submit Answer"):
                if ans:
                    review = safe_ask_ai(llm, f"Question: {st.session_state['hr_q']}. Candidate Answer: '{ans}'. Critique this answer. Is it professional? Does it use the STAR method? How to improve?")
                    st.write("### 📝 Feedback:")
                    st.markdown(review)