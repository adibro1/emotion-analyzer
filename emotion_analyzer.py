import streamlit as st
from textblob import TextBlob

# Streamlit UI
st.title("🔍 AI-Powered Text Emotion Analyzer")
st.write("Enter a sentence, and I'll analyze its emotion!")

# User Input
user_input = st.text_area("Enter text here...")

# Emotion Analysis
if st.button("Analyze Emotion"):
    if user_input:
        blob = TextBlob(user_input)
        sentiment = blob.sentiment.polarity  # Get sentiment polarity

        # Determine emotion
        if sentiment > 0:
            emotion = "😊 Positive"
        elif sentiment < 0:
            emotion = "😞 Negative"
        else:
            emotion = "😐 Neutral"

        # Display result
        st.success(f"Emotion Detected: **{emotion}**")
    else:
        st.warning("Please enter some text to analyze.")

