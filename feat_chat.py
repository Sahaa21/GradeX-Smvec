import streamlit as st
from utils import safe_ask_ai

def render_chat(llm):
    for m in st.session_state.chat_history: 
        st.chat_message(m['role']).write(m['content'])
        
    if q := st.chat_input("Ask GradeX about your studies..."): # <--- Change prompt     
        st.chat_message("user").write(q)
        st.session_state.chat_history.append({'role':'user','content':q})
        
        ans = safe_ask_ai(llm, f"Context: {st.session_state['raw_text'][:20000]}. Q: {q}")
        
        st.chat_message("assistant").write(ans)
        st.session_state.chat_history.append({'role':'assistant','content':ans})