import streamlit as st

st.set_page_config(page_title="AI Prediction", layout="centered")

st.title("AI Prediction", anchor=False)
st.markdown("""
Ask a question in plain language about a decision you’re facing.
AI Prediction compares possible outcomes, explains which one looks most likely,
and shows where the evidence is thin.

> Should I sell my meal planning guide for $9 or offer a free week first?

In this example, 41 of 212 visitors downloaded a free grocery list.
That shows interest, but how many would pay for a meal plan?
The report recommends starting with the $9 guide to find out.

You can explore the reasoning from different perspectives, then ask a
follow-up question like “What if I only make two sales in the first week?”
to see how that changes the recommendation.

[Try AI Prediction for free](https://aiprediction.io/) — no sign-up or card required.
""")
