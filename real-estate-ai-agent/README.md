# Real Estate AI Agent (LLM)

> A LangChain agent that answers property questions using a listings tool.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white) ![Gradio](https://img.shields.io/badge/Gradio-F97316?logo=gradio&logoColor=white)

## 🧩 Problem
Property search means juggling listings, prices, and locations across sources. People want one place to ask in plain language.

## 💡 Solution
An agent that interprets natural-language property questions and calls a listings tool for grounded answers. Runs offline on mock listings; uses a real LangChain tool-calling agent when a key is set. Swap the mock tool for any real listings API.

## 🛠️ Tech Stack
Python · LangChain · OpenAI (optional) · Gradio

## ▶️ How to Run
```bash
pip install -r requirements.txt
python app.py                  # offline mock mode
export OPENAI_API_KEY=sk-...   # optional agent mode
python app.py
```

## 📊 Results
- Grounded, live-data answers (no stale snapshots); response-time logged per query.

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
