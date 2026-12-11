import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(timeout=120000))
MODELS = ["gemini-3.5-flash-lite",
          "gemini-3.1-flash-lite",
          "gemini-3.6-flash",
          "gemini-3.8-flash"]

st.title("AI Website Builder")
idea = st.text_area("ಯಾವ ವೆಬ್‌ಸೈಟ್ ಬೇಕು?")

if st.button("Create") and idea:
    box = st.empty()
    for model in MODELS:
        html = ""
        try:
            box.info(f"{model} ಪ್ರಯತ್ನಿಸುತ್ತಿದೆ...")
            for part in client.models.generate_content_stream(
                model=model,
                contents=idea,
                config=types.GenerateContentConfig(
                    system_instruction="Return only one "
                    "complete HTML file with inline CSS "
                    "and JS. No markdown."),
            ):
                html += part.text or ""
                box.info(f"ತಯಾರಾಗುತ್ತಿದೆ... {len(html)}")
            break
        except Exception as e:
            html = ""
            st.warning(f"{model}: {str(e)[:150]}")
    if not html:
        st.error("ಈಗ ಆಗಲಿಲ್ಲ. ಸ್ವಲ್ಪ ಹೊತ್ತು ಬಿಟ್ಟು ಪ್ರಯತ್ನಿಸಿ.")
        st.stop()
    box.success("ರೆಡಿ!")
    html = html.replace("```html", "").replace("```", "")
    components.html(html, height=600, scrolling=True)
    st.download_button("Download", html, "index.html")
