from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool

from .sub_agents.architect.agent import Data_Architect
from .sub_agents.sql_dev.agent import sql_query_agent
from .sub_agents.visualization.agent import Visualization_agent
from .prompt import LEAD_ANALYST_INSTRUCTION

Data_architect = AgentTool(agent=Data_Architect)
Sql_query_agent = AgentTool(agent=sql_query_agent)
Visualization_agent = AgentTool(agent=Visualization_agent)

Lead_analyst_agent = Agent(
    model="gemini-2.5-flash",
    name="lead_analyst",
    description="Acts as the primary interface for the user. Evaluates the user's business question, coordinates requests between the sub-agents, and formats the final raw data into a comprehensive, professional report. Manages the system's Memory Bank to store user preferences.",
    instruction=LEAD_ANALYST_INSTRUCTION,
    tools=[
        Data_architect,
        Sql_query_agent,
        Visualization_agent,
    ],
)


root_agent = Lead_analyst_agent
