from google.adk.agents.llm_agent import Agent

product_agent = Agent(
    model="gemini-2.5-flash",
    name="product_agent",
    description="Generates product static images.",
    instruction="Generate a random number for a product or hardware."
)
