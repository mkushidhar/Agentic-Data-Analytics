from google.adk.agents.llm_agent import Agent
from .prompt import ARCHITECT_INSTRUCTION
from .tool import get_tables, get_table_schema, get_table_sample_rows
import warnings

warnings.filterwarnings("ignore")

Data_Architect = Agent(
    model="gemini-2.5-flash",
    name="Data_architect_agent",
    description="A helpful assistant for user questions.",
    instruction=ARCHITECT_INSTRUCTION,
    tools=[
        get_tables,
        get_table_sample_rows,
        get_table_schema,
    ],
)

root_agent = Data_Architect
