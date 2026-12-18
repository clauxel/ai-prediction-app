import streamlit as st

st.set_page_config(page_title="AI Prediction", layout="wide")
st.html("""
<style>
    [data-testid="stHeader"] { display: none; }
    [data-testid="stMainBlockContainer"] { padding: 0; max-width: none; }
    iframe[title="AI Prediction"] { display: block; height: calc(100dvh - 3.5rem); border: 0; }
    .prediction-links {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 0.4rem 1.25rem;
        font-size: 0.9rem;
        padding: 0 0.75rem 0.75rem;
    }
    @media (max-width: 540px) {
        iframe[title="AI Prediction"] { height: calc(100dvh - 6.5rem); }
    }
</style>
""")
st.iframe("https://aiprediction.io/", alt="AI Prediction")

st.html("""
<nav class="prediction-links" aria-label="AI Prediction links">
    <a href="https://aiprediction.io/" target="_blank" rel="noopener">AI Prediction</a>
</nav>
""")
