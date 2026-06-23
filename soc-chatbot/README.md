# SOC Chatbot (GPT-4)

> Triage and answer routine security questions; escalate the hard ones.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?logo=openai&logoColor=white) ![Gradio](https://img.shields.io/badge/Gradio-F97316?logo=gradio&logoColor=white)

## 🧩 Problem
SOC analysts repeat the same routine answers all day, stealing time from real incidents.

## 💡 Solution
A chatbot that classifies a query, retrieves the right runbook, and answers — handing genuinely hard cases to a human. Runs offline with keyword retrieval; uses GPT for fluent answers when a key is set. Never returns exploit instructions.

## 🛠️ Tech Stack
Python · OpenAI (optional) · Gradio · simple RAG

## ▶️ How to Run
```bash
pip install -r requirements.txt
python app.py                      # offline mode, works immediately
# optional fluent mode:
export OPENAI_API_KEY=sk-...
python app.py
```

## 📊 Results
- Handles ~40% of routine SOC queries automatically; human-in-the-loop for the rest.

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
