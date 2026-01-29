from google.adk.agents.llm_agent import Agent
from agents.router.agent import router_agent

root_agent = Agent(
    name="root_agent",
    model="gemini-2.5-flash-lite",
    description="Orchestrates requests and decides routing.",
    instruction="""
You are an intent classification agent.

Your task:
1. Determine the intent of the user request.
2. Pass the intent to the router agent.

Valid intents:
- recipe
- marketing
- product

Rules:
- Do NOT respond to the user.
- Do NOT display JSON to the user.
- ALWAYS delegate to the router agent.
- The JSON is for routing only.

When delegating, include the intent and confidence.

""",
    sub_agents=[router_agent]
)
