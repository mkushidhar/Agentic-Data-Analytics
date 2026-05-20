from google.adk.agents.llm_agent import Agent
from .tools import generate_chart
from .prompt import VISUALIZATION_AGENT_INSTRUCTION

Visualization_agent= Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="""Receives tabular results from the SQL Developer and generates appropriate charts, graphs, or visualizations for the final report.""",
    instruction=VISUALIZATION_AGENT_INSTRUCTION,
    tools=[
        generate_chart,
    ],
)

root_agent = Visualization_agent