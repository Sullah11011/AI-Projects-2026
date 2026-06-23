# 🚀 40 AI Project Notebooks — Agentic · Generative · Physical AI

A portfolio of **40 hands-on Jupyter notebooks** spanning three frontiers of modern AI:
autonomous **agentic systems**, **generative** multi-modal apps, and **physical / real-world** AI.

Each notebook is a self-contained starter: clear documentation, a runnable pipeline, and
explicit extension points. Notebooks that need external APIs **fall back to safe stubs/mock
data**, so the whole pipeline runs end-to-end even before you add credentials.

---

## 📂 Repository structure

```
.
├── 01_agentic_ai/        # 15 autonomous-agent projects
├── 02_generative_ai/     # 15 generative AI + Hugging Face projects
├── 03_physical_ai/       # 10 real-world / robotics / sensing projects
├── requirements.txt
└── README.md
```

---

## 🧠 Agentic AI (Autonomous Systems)

| # | Project | What it does |
|---|---------|--------------|
| 01 | Multi-Agent Research Paper Writer | Planner→Researcher→Writer→Critic agents write a full paper |
| 02 | AI CEO Agent | Strategic decisions from live market + KPI signals |
| 03 | Self-Improving Code Reviewer | Review loop that updates its own rubric |
| 04 | Autonomous Bug Hunting Agent | Static analysis + LLM fix suggestions (defensive) |
| 05 | AI Project Manager Agent | Decomposes goals → Trello/Jira tickets |
| 06 | Multi-Agent Debate System | Pro/Con agents debate, a Judge decides |
| 07 | Autonomous Trading Strategy Agent | Backtests + LLM strategy critique (educational) |
| 08 | AI Cybersecurity SOC Analyst | Log triage + anomaly scoring (defensive) |
| 09 | Incident Response Orchestrator | Playbook-driven IR workflow (defensive) |
| 10 | Autonomous Data Scientist | EDA → model → plain-language report |
| 11 | AI Email Negotiation Agent | Goal-aware reply drafting (Gmail-ready) |
| 12 | Resume Screening Hiring Agent | Explainable, bias-aware candidate ranking |
| 13 | AI Legal Assistant Agent | RAG over case law + cited reasoning |
| 14 | Autonomous DevOps Deployment | Gated CI/CD with auto-rollback |
| 15 | AI API Orchestration Agent | Tool-using ReAct-style orchestration loop |

## 🤖 Generative AI (Hugging Face + APIs)

| # | Project | What it does |
|---|---------|--------------|
| 01 | Multi-Modal Story Generator | Story + illustrations + narration |
| 02 | AI Video Script + Scene Generator | Script, shot list, B-roll, YouTube refs |
| 03 | Personalized Course Generator | Curriculum, lessons, auto-graded quizzes |
| 04 | AI Meme Generator + Trend Detection | Reddit trends → captioned memes |
| 05 | Paper Summarizer + Visual Explainer | Layered summary + diagram spec |
| 06 | Code-to-Flowchart Generator | AST → Mermaid flowchart |
| 07 | AI Podcast Creator | Two-host script → synthesized audio |
| 08 | Real-Time News Bias Detector | Cross-source framing comparison |
| 09 | AI Fashion Designer | Outfit concepts + rendered lookbook |
| 10 | Synthetic Dataset Generator | Schema-driven labelled data for ML |
| 11 | AI Book Writer + Chapter Memory | Continuity via a persistent story bible |
| 12 | AI Music Composer | LLM melody plan → MIDI (+ MusicGen) |
| 13 | AI Interview Simulator | HR/technical mock interviews + scoring |
| 14 | AI Product Description Engine | Bulk SEO e-commerce copy |
| 15 | Multilingual Real-Time Translator | Speech + text, context-preserving |

## 🦾 Physical AI / Real-World Systems

| # | Project | What it does |
|---|---------|--------------|
| 01 | Smart Surveillance Drone AI | Object detection + anomaly flagging |
| 02 | Autonomous Robot Navigation | A* path planning (ROS-ready) |
| 03 | AI Smart Farming System | Crop health + sensor-driven irrigation |
| 04 | Home Energy Optimization | Tariff-aware appliance scheduling |
| 05 | Self-Driving Mini Car (RL) | Q-learning line-following agent |
| 06 | Smart Traffic Control AI | Adaptive signal timing from vehicle counts |
| 07 | AI Disaster Detection | USGS/weather feeds → tiered alerts |
| 08 | Health Monitoring Wearable | Biosensor anomaly detection (wellness) |
| 09 | Robotic Arm Object Sorting | Vision + inverse-kinematics pick-and-place |
| 10 | Smart Warehouse Automation | Inventory + robot task routing |

---

## 🛠️ Getting started

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
pip install -r requirements.txt
jupyter lab          # or: jupyter notebook
```

Open any notebook and run the cells top to bottom. To enable live LLM calls, set your key:

```python
import os
os.environ["ANTHROPIC_API_KEY"] = "sk-ant-..."   # or swap the llm() helper for any provider
```

Most notebooks share a small, provider-agnostic `llm()` helper — replace its body to use
OpenAI, a local model, or Hugging Face instead.

---

## ⚠️ Responsible use

- **Cybersecurity** notebooks (SOC analyst, incident response, bug hunting) are **defensive** —
  for systems you own or are authorised to operate.
- **Trading** and **legal/health** notebooks are **educational/informational only** — not
  financial, legal, or medical advice.
- Surveillance and data-generation projects should respect privacy and applicable law.

---

## 📄 License

MIT — free to use, modify, and build on. Attribution appreciated.

> Built as a learning + portfolio collection across Agentic, Generative, and Physical AI.
