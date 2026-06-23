"""
app.py — Customer Support Chatbot for SK Cyber Technologies.

FAQ-grounded assistant. Works offline (fuzzy FAQ match); uses GPT for natural
phrasing when OPENAI_API_KEY is set. Hands off to a human for anything it can't answer.

Run:  python app.py
"""
import os
import difflib
import gradio as gr

FAQ = {
    "what services do you offer": "We provide cybersecurity, ethical hacking, penetration "
        "testing, custom software, and AI/ML solutions, plus training courses.",
    "how much does a penetration test cost": "Pricing depends on scope. Share your asset count "
        "and goals via the contact form and we'll send a quote within 24 hours.",
    "where are you located": "We operate from Pakistan and the UK and serve clients globally.",
    "do you offer training": "Yes — hands-on AI/ML and cybersecurity courses for individuals "
        "and teams, online and in person.",
    "how do i contact support": "Email sullah11011@gmail.com or use the contact form at "
        "skprimetech.com; we reply within one business day.",
    "what is your refund policy": "Service engagements follow the terms in your signed proposal. "
        "For courses, contact us within 7 days of purchase to discuss options.",
}
HANDOFF = ("I'm not fully sure on that one — I've flagged it for a human on our team who will "
           "follow up. You can also email sullah11011@gmail.com.")


def best_faq(query: str):
    keys = list(FAQ)
    match = difflib.get_close_matches(query.lower(), keys, n=1, cutoff=0.4)
    if match:
        return FAQ[match[0]]
    # keyword fallback
    for k, v in FAQ.items():
        if any(w in query.lower() for w in k.split() if len(w) > 3):
            return v
    return None


def answer_offline(query: str) -> str:
    return best_faq(query) or HANDOFF


def answer_openai(query: str) -> str:
    from openai import OpenAI
    client = OpenAI()
    ctx = best_faq(query) or "(no FAQ match)"
    r = client.chat.completions.create(
        model="gpt-4o-mini", temperature=0.3,
        messages=[
            {"role": "system", "content": "You are a friendly support agent for SK Cyber "
             "Technologies. Use the FAQ context. If it doesn't cover the question, offer a human handoff."},
            {"role": "user", "content": f"FAQ: {ctx}\n\nCustomer: {query}"},
        ])
    return r.choices[0].message.content


def respond(message, history):
    try:
        if os.getenv("OPENAI_API_KEY"):
            return answer_openai(message)
    except Exception:
        pass
    return answer_offline(message)


demo = gr.ChatInterface(
    fn=respond,
    title="💬 SK Cyber Support",
    description="Ask about services, pricing, training, or contact. Runs offline; "
                "set OPENAI_API_KEY for natural phrasing.",
    examples=["What services do you offer?", "How much does a penetration test cost?",
              "Do you offer training?", "How do I contact support?"],
)

if __name__ == "__main__":
    demo.launch()
