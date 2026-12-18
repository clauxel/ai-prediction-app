import streamlit as st

st.set_page_config(page_title="AI Prediction", layout="wide")
st.html("""
<style>
    [data-testid="stHeader"] { display: none; }
    [data-testid="stMainBlockContainer"] { padding: 0; max-width: none; }
    iframe[title="AI Prediction"] { display: block; height: 100dvh; border: 0; }
</style>
""")
st.iframe("https://aiprediction.io/", alt="AI Prediction")
