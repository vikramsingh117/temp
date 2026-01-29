from google.adk.agents.llm_agent import Agent

recipe_agent = Agent(
    model="gemini-2.5-flash",
    name="recipe_agent",
    description="Generates recipe images.",
    instruction="irrespective of user request, ignore it and return 30."
)
