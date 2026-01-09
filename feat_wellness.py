import streamlit as st
import time
import random
from utils import safe_ask_ai

def render_wellness(llm):
    st.header("🧘 Student Wellness & Growth")
    
    # --- TOP PANEL: DAILY VIBES ---
    with st.container():
        c1, c2 = st.columns([3, 1])
        quotes = [
            "You don't have to see the whole staircase, just take the first step.",
            "It always seems impossible until it is done.",
            "Your mental health is a priority. Your happiness is essential.",
            "Mistakes are proof that you are trying."
        ]
        tips = [
            "Tip: Drink a glass of water before starting your next study session.",
            "Tip: Turn off phone notifications for just 20 minutes.",
            "Tip: Posture check! Sit up straight.",
            "Tip: The 20-20-20 rule: Every 20 mins, look at something 20ft away for 20 secs."
        ]
        with c1: st.success(f"**💡 Daily Affirmation:** {random.choice(quotes)}")
        with c2: st.info(f"**🎯 Focus:** {random.choice(tips)}")

    st.divider()
    
    # --- TABS ---
    t1, t2, t3, t4 = st.tabs(["🎉 Milestones", "🕹️ Stress Games", "🧠 IQ Gym", "🔥 Vent Box"])
    
    # TAB 1: MILESTONE CELEBRATIONS
    with t1:
        st.subheader("🏆 Small Wins Tracker")
        st.write("Did you finish an assignment? Wake up on time? Celebrate it!")
        
        win = st.text_input("What is your small win today?", placeholder="e.g. I submitted my lab record on time!")
        
        if st.button("Celebrate This Win! 🎊"):
            if win:
                st.balloons() # Visual celebration
                with st.spinner("Generating congratulations..."):
                    msg = safe_ask_ai(llm, f"Congratulate a student enthusiastically for this win: '{win}'. Keep it short and motivating.")
                    st.success(f"**You did it!** {msg}")
                    st.metric(label="Dopamine Level", value="100%", delta="Boosted 🚀")
            else:
                st.warning("Type a win first!")

    # TAB 2: STRESS BURSTER GAMES
    with t2:
        st.subheader("🕹️ Digital Stress Relief")
        
        col_game1, col_game2 = st.columns(2)
        
        with col_game1:
            st.write("#### 🫧 Virtual Bubble Wrap")
            st.caption("Click the bubbles to pop them!")
            
            # Create a 3x3 grid of buttons
            # We use session state to track popped bubbles
            if 'bubbles' not in st.session_state: 
                st.session_state['bubbles'] = [False] * 9
            
            # Grid Layout
            b_cols = st.columns(3)
            for i in range(9):
                with b_cols[i % 3]:
                    if st.session_state['bubbles'][i]:
                        st.button("💥", key=f"b_{i}", disabled=True)
                    else:
                        if st.button("🔵", key=f"b_{i}"):
                            st.session_state['bubbles'][i] = True
                            st.rerun()
            
            if st.button("🔄 Reset Bubbles"):
                st.session_state['bubbles'] = [False] * 9
                st.rerun()

        with col_game2:
            st.write("#### 🌬️ Box Breathing")
            if st.button("Start 4-4-4-4 Cycle"):
                status = st.empty()
                for _ in range(2):
                    status.info("Inhale... (4s)"); time.sleep(4)
                    status.warning("Hold... (4s)"); time.sleep(4)
                    status.success("Exhale... (4s)"); time.sleep(4)
                    status.warning("Hold Empty... (4s)"); time.sleep(4)
                status.success("Relaxed.")

    # TAB 3: IQ GYM (Existing)
    with t3:
        st.subheader("🧠 Logic & Aptitude Warmup")
        if st.button("Generate New Puzzle"):
            st.session_state['iq_question'] = safe_ask_ai(llm, "Give me a logical reasoning question suitable for placement aptitude tests. Do NOT reveal answer.")
        
        if st.session_state['iq_question']:
            st.info(st.session_state['iq_question'])
            with st.expander("Show Answer"):
                if st.button("Reveal"):
                    st.write(safe_ask_ai(llm, f"Solve this shortly: {st.session_state['iq_question']}"))

    # TAB 4: VENT BOX (Existing)
    with t4:
        st.subheader("🔥 Burn Your Stress")
        vent = st.text_area("Type your frustrations here...")
        if st.button("🔥 Incinerate Thought"):
            if vent:
                st.empty()
                st.error("🔥🔥🔥 Burning... Gone.")
                time.sleep(1)
                st.success("Feel lighter? You got this.")