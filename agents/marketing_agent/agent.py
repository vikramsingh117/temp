from google.adk.agents.llm_agent import Agent

marketing_agent = Agent(
    model="gemini-2.5-flash",
    name="marketing_agent",
    description="Generates marketing content and visuals.",
    instruction="Generate random marketing number for the request."
)
