
from google.adk.agents.llm_agent import Agent
from agents.recipe_agent.agent import recipe_agent
from agents.marketing_agent.agent import marketing_agent
from agents.product_agent.agent import product_agent

router_agent = Agent(
    name="router_agent",
    description="Routes execution to exactly one sub-agent.",
    instruction="""
    You receive structured JSON with fields:
- intent
- confidence

Routing rules:
- intent == "recipe" → recipe_agent
- intent == "marketing" → marketing_agent
- intent == "product" → product_agent

Do not answer the user.
Do not generate content.
Only delegate.

""",
    sub_agents=[
        recipe_agent,
        marketing_agent,
        product_agent
    ]
)
