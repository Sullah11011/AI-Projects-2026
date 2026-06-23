"""
app.py — Real Estate AI Agent.

An agent that answers property questions using a (mock) listings tool. Runs
offline with a rule-based responder; if OPENAI_API_KEY is set it uses a LangChain
agent that can call the tool. Swap the mock tool for a real listings API.

Run:  python app.py
"""
import os
import json
import gradio as gr

# ---------------- mock listings "API" (replace with a real one) ----------------
LISTINGS = [
    {"id": 1, "city": "Lahore", "beds": 3, "price": 28000000, "type": "house"},
    {"id": 2, "city": "Lahore", "beds": 2, "price": 16000000, "type": "apartment"},
    {"id": 3, "city": "Karachi", "beds": 4, "price": 45000000, "type": "house"},
    {"id": 4, "city": "Islamabad", "beds": 3, "price": 35000000, "type": "house"},
    {"id": 5, "city": "Karachi", "beds": 2, "price": 19000000, "type": "apartment"},
]


def search_listings(city: str = "", max_price: int = 0, min_beds: int = 0) -> str:
    """Search property listings. Returns matching listings as JSON."""
    res = [l for l in LISTINGS
           if (not city or l["city"].lower() == city.lower())
           and (not max_price or l["price"] <= max_price)
           and (not min_beds or l["beds"] >= min_beds)]
    return json.dumps(res, indent=2) if res else "No matching listings."


# ---------------- offline rule-based responder ----------------
def answer_offline(query: str) -> str:
    q = query.lower()
    city = next((c for c in ["lahore", "karachi", "islamabad"] if c in q), "")
    beds = next((int(c) for c in q.split() if c.isdigit() and int(c) <= 10), 0)
    res = search_listings(city=city.title() if city else "", min_beds=beds)
    return (f"Here's what I found"
            f"{' in ' + city.title() if city else ''}"
            f"{' with ' + str(beds) + '+ beds' if beds else ''}:\n{res}")


# ---------------- LangChain agent path ----------------
def answer_agent(query: str) -> str:
    from langchain_openai import ChatOpenAI
    from langchain.agents import tool, AgentExecutor, create_tool_calling_agent
    from langchain_core.prompts import ChatPromptTemplate

    @tool
    def listings_tool(city: str = "", max_price: int = 0, min_beds: int = 0) -> str:
        """Search property listings by city, max_price (PKR), and min_beds."""
        return search_listings(city, max_price, min_beds)

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful real-estate assistant. Use the listings tool to answer "
                   "with real data. Be concise and friendly."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    agent = create_tool_calling_agent(llm, [listings_tool], prompt)
    executor = AgentExecutor(agent=agent, tools=[listings_tool], verbose=False)
    return executor.invoke({"input": query})["output"]


def respond(message, history):
    try:
        if os.getenv("OPENAI_API_KEY"):
            return answer_agent(message)
    except Exception as e:
        return f"(agent error, using offline) \n{answer_offline(message)}\n[{e}]"
    return answer_offline(message)


demo = gr.ChatInterface(
    fn=respond,
    title="🏠 Real Estate AI Agent",
    description="Ask about properties by city, budget, or bedrooms. Runs offline on mock "
                "listings; set OPENAI_API_KEY to use the LangChain agent. Swap in a real API for production.",
    examples=["Show me houses in Lahore", "3 bedroom homes in Islamabad",
              "What apartments are in Karachi?"],
)

if __name__ == "__main__":
    demo.launch()
