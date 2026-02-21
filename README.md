# 🌍 Bilingual Sentiment Analyzer

A lightweight sentiment analysis web app that supports both **Arabic and English** input. Built with LangChain and Gemini 2.5 Flash, it classifies text as positive or negative and optionally provides an explanation — all returned in structured JSON.

---

## 🗂 Project Structure

```
project/
├── app.py              # Streamlit frontend
├── chains.py           # LangChain chain definitions and analyze_sentiment logic
├── llm.py              # Gemini LLM setup
├── prompts.py          # Prompt templates (with/without explanation)
├── requirements.txt    # Python dependencies
├── .env                # Your local secrets (not committed)
└── .env.example        # Example env file
```

---

## ⚙️ How It Works

1. The user enters a sentence (Arabic or English) in the Streamlit interface.
2. They choose whether they want an **explanation** alongside the sentiment.
3. The appropriate prompt template is selected and sent to **Gemini 2.5 Flash** via LangChain.
4. The model returns a structured **JSON response** with the sentiment label in the input language.
5. The app parses and renders the JSON — with a fallback that displays raw output if parsing fails.

**Output examples:**

English input:
```json
{
  "sentence": "The product is amazing!",
  "sentiment": "positive",
  "explanation": "The word 'amazing' expresses strong positive feelings about the product."
}
```

Arabic input:
```json
{
  "sentence": "المنتج رائع جداً!",
  "sentiment": "إيجابي",
  "explanation": "كلمة 'رائع' تعبر عن مشاعر إيجابية قوية تجاه المنتج."
}
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd project
```

### 2. Create and activate a virtual environment

```bash
python -m venv myvenv
source myvenv/bin/activate  # On Windows: myvenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

### 5. Run the app

```bash
streamlit run app.py
```

---

## 🔀 Output Modes

| Mode | Fields Returned |
|---|---|
| **With explanation** | `sentence`, `sentiment`, `explanation` |
| **Without explanation** | `sentence`, `sentiment` |

The explanation is always generated **in the same language as the input** — Arabic explanation for Arabic input, English for English.

---

## 🛡️ Robustness

The app includes a JSON extraction utility that handles cases where the LLM wraps its response in markdown code blocks or adds extra text around the JSON object — ensuring reliable parsing regardless of model output formatting.

---

## 🧰 Tech Stack

- **[Gemini 2.5 Flash](https://deepmind.google/technologies/gemini/)** — Fast, multilingual LLM by Google
- **[LangChain](https://www.langchain.com/)** — Prompt management and chain orchestration
- **[Streamlit](https://streamlit.io/)** — Web interface
