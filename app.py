import streamlit as st
import streamlit.components.v1 as components
from anthropic import Anthropic

client = Anthropic()

st.title("AI Website Builder")
idea = st.text_area("ಯಾವ ವೆಬ್‌ಸೈಟ್ ಬೇಕು?")

if st.button("Create") and idea:
    with st.spinner("ತಯಾರಾಗುತ್ತಿದೆ..."):
        msg = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=16000,
            system="Return only one complete HTML file "
                   "with inline CSS and JS. No markdown.",
            messages=[{"role": "user", "content": idea}],
        )
    html = "".join(b.text for b in msg.content if b.type == "text")
    components.html(html, height=600, scrolling=True)
    st.download_button("Download", html, "index.html")
