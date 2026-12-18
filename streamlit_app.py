import streamlit as st

st.set_page_config(page_title="AI Prediction App", layout="centered")
st.title("AI Prediction — Scenario Analysis")
st.write("Explore how different probability assumptions affect potential outcomes.")

probability = st.slider("Estimated event probability (%)", 0, 100, 60)
trials = st.slider("Number of events", 10, 1000, 100)

expected = trials * probability / 100
st.metric("Expected successful events", f"{expected:.1f}")
st.metric("Expected remaining events", f"{trials - expected:.1f}")
st.bar_chart({"Expected events": [expected, trials - expected]})

st.caption(
    "An illustrative calculation based on user-selected assumptions, "
    "not an AI-generated forecast."
)
st.subheader("Explore AI Prediction")
st.markdown("""
- [AI Prediction](https://aiprediction.io/)
- [Predictive Analysis](https://aiprediction.io/predictive-analysis/)
- [AI Football Prediction](https://aiprediction.io/ai-football-prediction/)
""")
