import streamlit as st
import json
import re
from chains import analyze_sentiment


st.set_page_config(page_title="Sentiment Analyzer", layout="centered")

st.title("🌍 Bilingual Sentiment Analyzer")
st.write("Supports **Arabic & English** using Gemini 2.5 Flash")

sentence = st.text_area("Enter your sentence")

mode = st.radio(
    "Choose output mode",
    ["With explanation", "Without explanation"]
)


def extract_json(text: str) -> str:
    """
    Extract the first JSON object found in a string.
    Handles cases where the LLM wraps JSON in ```json blocks
    or adds extra text.
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON object found")
    return match.group()


if st.button("Analyze"):
    if not sentence.strip():
        st.warning("Please enter a sentence")
    else:
        explain = mode == "With explanation"
        raw_response = analyze_sentiment(sentence, explain)

        try:
            clean_json = extract_json(raw_response)
            parsed = json.loads(clean_json)
            st.json(parsed)

        except Exception:
            st.error("Model did not return valid JSON")
            st.code(raw_response)
