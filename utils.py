import streamlit as st
import time
import re
import json
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# --- 🔑 API KEY VAULT ---
# ⚠️ IMPORTANT: Keep this list EMPTY when uploading to GitHub.
# If you run this locally, you can paste keys here, but delete them before pushing code.
API_KEYS = [
    # "Paste Key 1 Here (Local Only)",
    # "Paste Key 2 Here (Local Only)",
]

def safe_ask_ai(api_key_source, prompt_text, fallback="AI is busy. Try again."):
    """
    Smart AI Caller that handles two scenarios:
    1. Judge Mode: Judge enters a key in the Sidebar (passed as 'api_key_source').
    2. Local Mode: You use the hardcoded API_KEYS list above.
    """
    
    # 1. Determine which keys to use
    active_keys = []
    
    # Check if a specific key was passed from the Sidebar
    if isinstance(api_key_source, str) and api_key_source.startswith("AIza"):
        active_keys = [api_key_source]
    # Otherwise, check if we have hardcoded keys in the Vault
    elif len(API_KEYS) > 0:
        active_keys = API_KEYS
    else:
        # No keys found anywhere
        return "⚠️ Error: No API Key provided. Please enter a key in the sidebar."

    # 2. Try the keys (Rotation Logic)
    for i, key in enumerate(active_keys):
        try:
            # Create connection
            llm = ChatGoogleGenerativeAI(
                model="gemini-1.5-flash", 
                google_api_key=key,
                temperature=0.7
            )
            
            # Ask AI
            response = llm.invoke([HumanMessage(content=prompt_text)])
            return response.content
            
        except Exception as e:
            error_msg = str(e)
            # If it's a quota/busy error, try the next key
            if "429" in error_msg or "403" in error_msg or "503" in error_msg:
                continue 
            else:
                # If it's a real error (like bad prompt), stop trying
                continue

    # If all attempts fail
    st.error("❌ Critical: All API Keys failed or are invalid.")
    return fallback

def clean_and_parse_json(ai_response):
    """Robustly extracts JSON from AI text using Regex."""
    if not ai_response or "Error:" in ai_response: return None
    try:
        match = re.search(r'\[.*\]', ai_response, re.DOTALL)
        if match: return json.loads(match.group())
        match = re.search(r'\{.*\}', ai_response, re.DOTALL)
        if match: return json.loads(match.group())
        clean = ai_response.replace("```json", "").replace("```", "").strip()
        return json.loads(clean)
    except: return None

def normalize_courses(courses_list):
    """Fixes inconsistent JSON keys."""
    cleaned = []
    if not isinstance(courses_list, list): return [] 
    for c in courses_list:
        new_c = {
            'course_code': c.get('course_code') or c.get('code') or "UNKNOWN",
            'course_name': c.get('course_name') or c.get('name') or "Unknown Course",
            'credits': float(c.get('credits') or c.get('credit') or 0),
            'semester': c.get('semester') or "I",
            'prerequisites': c.get('prerequisites') or "None"
        }
        cleaned.append(new_c)
    return cleaned