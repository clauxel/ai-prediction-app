import streamlit as st

st.set_page_config(page_title="AI Prediction", layout="wide")
st.html("""
<style>
    [data-testid="stHeader"] { display: none; }
    [data-testid="stMainBlockContainer"] { padding: 0; max-width: none; }
    [data-testid="stElementContainer"]:has(> iframe[title="AI Prediction"]) {
        min-height: calc(100dvh - 3.5rem) !important;
        height: calc(100dvh - 3.5rem) !important;
        max-height: none !important;
    }
    iframe[title="AI Prediction"] { display: block; height: 100%; border: 0; }
    .prediction-links { text-align: center; font-size: 0.95rem; }
    .prediction-links a { color: inherit; text-decoration: underline; }
</style>
""")
st.iframe("https://aiprediction.io/", alt="AI Prediction")

st.html("""
<nav class="prediction-links" aria-label="AI Prediction links">
    <a href="https://aiprediction.io/" target="_blank" rel="noopener">AI Prediction</a>
</nav>
""")
