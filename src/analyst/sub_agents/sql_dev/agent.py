from google.adk.agents.llm_agent import Agent
from .prompt import SQL_PROMPT
from .tools import execute_duckdb_query
import warnings

warnings.filterwarnings("ignore")

sql_query_agent = Agent(
    model="gemini-2.5-flash",
    name="sql_query_agent",
    description="Receives the logical schema from the Data Architect and the business requirement from the Lead Analyst. Drafts highly optimized analytical queries tailored for DuckDB, executes them against the data lake, and returns the tabular results",
    instruction=SQL_PROMPT,
    tools=[
        execute_duckdb_query,
    ],
)

root_agent = sql_query_agent
