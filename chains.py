from llm import get_llm
from prompts import (
prompt_with_explanation,
prompt_without_explanation
)


llm = get_llm()


chain_with_explanation = prompt_with_explanation | llm

chain_without_explanation = prompt_without_explanation | llm


def analyze_sentiment(sentence: str, explain: bool = True) -> str:
    if explain:
        response = chain_with_explanation.invoke({"sentence": sentence})
    else:
        response = chain_without_explanation.invoke({"sentence": sentence})

    return response.content