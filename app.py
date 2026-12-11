import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types

client = genai.Client()

st.title("AI Website Builder")
idea = st.text_area("ಯಾವ ವೆಬ್‌ಸೈಟ್ ಬೇಕು?")

if st.button("Create") and idea:
    with st.spinner("ತಯಾರಾಗುತ್ತಿದೆ..."):
        res = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=idea,
            config=types.GenerateContentConfig(
                system_instruction="Return only one complete "
                "HTML file with inline CSS and JS. No markdown."
            ),
        )
    html = res.text.replace("```html", "").replace("```", "")
    components.html(html, height=600, scrolling=True)
    st.download_button("Download", html, "index.html")
