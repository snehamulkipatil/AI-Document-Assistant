import streamlit as st
import os
import time
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("❌ GOOGLE_API_KEY not found in .env file. Please add it as: GOOGLE_API_KEY=your_key_here")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-3.6-flash")

st.title("AI Document Assistant")
question = st.text_input("Ask anything")

if st.button("Generate"):
    if question:
        max_retries = 3
        for attempt in range(max_retries):
            try:
                with st.spinner("Generating response..."):
                    response = model.generate_content(question)
                    st.write(response.text)
                break
            except Exception as e:
                error_msg = str(e)
                if "429" in error_msg or "quota" in error_msg.lower():
                    if attempt < max_retries - 1:
                        wait_time = 60 * (attempt + 1)
                        st.warning(f"⏳ Rate limit hit. Retrying in {wait_time} seconds... (Attempt {attempt + 2}/{max_retries})")
                        time.sleep(wait_time)
                    else:
                        st.error("❌ Free tier quota exhausted. You can:\n"
                                 "1. **Wait a few minutes** and try again\n"
                                 "2. **Wait until tomorrow** for daily quota to reset\n"
                                 "3. **Get a new API key** from [Google AI Studio](https://aistudio.google.com/apikey)\n"
                                 "4. **Upgrade to a paid plan** at [Google AI](https://ai.google.dev)")
                else:
                    st.error(f"❌ Error: {e}")
                    break
    else:
        st.warning("⚠️ Please enter a question first.")
