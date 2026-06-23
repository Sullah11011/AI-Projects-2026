"""
app.py — SOC Assistant chatbot.

Classifies a security query, retrieves relevant knowledge, and answers.
Works WITHOUT an API key (keyword retrieval + templated answers); if
OPENAI_API_KEY is set, it uses GPT for fluent answers grounded in the KB.

Run:  python app.py    (opens a Gradio chat)
"""
import os
import gradio as gr

# ---------- tiny knowledge base (extend with your runbooks) ----------
KB = {
    "phishing": "Phishing: verify sender domain, do not click links, report to SOC, "
                "isolate the host if credentials were entered, and reset affected passwords.",
    "ransomware": "Ransomware: isolate affected systems from the network immediately, "
                  "preserve evidence, identify patient zero, restore from clean backups, "
                  "and do not pay without legal/exec guidance.",
    "brute force": "Brute-force login: check for spikes in failed auth, enable account lockout "
                   "and MFA, block offending IPs, and review for any successful follow-on login.",
    "ddos": "DDoS: engage upstream/CDN mitigation, rate-limit, enable WAF rules, and scale "
            "or geo-block as needed while monitoring origin health.",
    "policy": "Password policy: minimum 14 characters, MFA required, 90-day rotation for "
              "privileged accounts, and no reuse across systems.",
    "siem": "SIEM triage: dedupe alerts, enrich with asset/user context, correlate across "
            "sources, and escalate only high-confidence, high-impact alerts.",
}
CATEGORIES = ["alert/triage", "how-to", "policy", "incident-response"]


def classify(query: str) -> str:
    q = query.lower()
    if any(w in q for w in ["how do", "how to", "steps", "guide"]):
        return "how-to"
    if "policy" in q or "should we" in q or "required" in q:
        return "policy"
    if any(w in q for w in ["under attack", "breach", "compromised", "incident", "ransomware"]):
        return "incident-response"
    return "alert/triage"


def retrieve(query: str) -> str:
    q = query.lower()
    hits = [v for k, v in KB.items() if k in q]
    return "\n".join(hits) if hits else ""


def answer_offline(query: str) -> str:
    cat = classify(query)
    ctx = retrieve(query)
    body = ctx or ("No direct runbook match. Escalate to a human analyst with full alert context. "
                   "Add this topic to the knowledge base for next time.")
    return f"[{cat}]\n{body}"


def answer_openai(query: str) -> str:
    from openai import OpenAI
    client = OpenAI()
    ctx = retrieve(query) or "(no KB match — answer generally but flag low confidence)"
    cat = classify(query)
    msg = [
        {"role": "system", "content": "You are a concise SOC assistant. Use ONLY the provided "
         "context where possible. Never provide exploit instructions. Escalate hard cases to a human."},
        {"role": "user", "content": f"Category: {cat}\nContext:\n{ctx}\n\nQuestion: {query}"},
    ]
    r = client.chat.completions.create(model="gpt-4o-mini", messages=msg, temperature=0.2)
    return f"[{cat}]\n{r.choices[0].message.content}"


def respond(message, history):
    try:
        if os.getenv("OPENAI_API_KEY"):
            return answer_openai(message)
    except Exception as e:
        return f"(LLM error, falling back) {answer_offline(message)}\n\n[{e}]"
    return answer_offline(message)


demo = gr.ChatInterface(
    fn=respond,
    title="🛡️ SOC Assistant",
    description="Ask about phishing, ransomware, brute force, DDoS, SIEM triage, or policy. "
                "Runs offline; set OPENAI_API_KEY for fluent answers. Routine queries answered, "
                "hard cases escalated to a human.",
    examples=["How do I respond to ransomware?", "What is our password policy?",
              "We're seeing a brute force on the VPN", "How should I triage SIEM alerts?"],
)

if __name__ == "__main__":
    demo.launch()
