from langchain_core.prompts import ChatPromptTemplate


# Approach 1: Sentiment + Explanation
prompt_with_explanation = ChatPromptTemplate.from_template(
"""
You are a sentiment analysis expert.


Analyze the sentiment of the following sentence.
The sentence can be in Arabic or English.


Return the result strictly in JSON format:
{{
"sentence": "{sentence}",
"sentiment": "positive" or "negative for english review, and إيجابي أو سلبي for arabic review",
"explanation": "clear explanation in the same language as the input if english then the explanation is in english only
                if the input language is arabic then the explanation in arabic only"
}}
"""
)


# Approach 2: Sentiment Only
prompt_without_explanation = ChatPromptTemplate.from_template(
"""
You are a sentiment analysis expert.


Analyze the sentiment of the following sentence.
The sentence can be in Arabic or English.


Return the result strictly in JSON format:
{{
"sentence": "{sentence}",
"sentiment": "positive" or "negative for english review, and إيجابي أو سلبي for arabic review""
}}
"""
)