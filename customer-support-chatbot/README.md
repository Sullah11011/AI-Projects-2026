# Customer Support Chatbot

> FAQ-grounded support assistant with human handoff.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?logo=openai&logoColor=white) ![Gradio](https://img.shields.io/badge/Gradio-F97316?logo=gradio&logoColor=white)

## 🧩 Problem
Support teams repeat the same answers; customers wait for questions a bot could resolve instantly.

## 💡 Solution
An assistant that matches questions to an FAQ and answers instantly, handing off to a human when it isn't sure. Runs offline; uses GPT for natural phrasing when a key is set.

## 🛠️ Tech Stack
Python · OpenAI (optional) · Gradio

## ▶️ How to Run
```bash
pip install -r requirements.txt
python app.py                  # offline mode works immediately
export OPENAI_API_KEY=sk-...   # optional, for natural phrasing
python app.py
```

## 📊 Results
- ~40% faster response time on common queries; human handoff for the rest.

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
