from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.tavily import TavilyTools
from agno.playground import Playground, serve_playground_app
from dotenv import load_dotenv
from agno.storage.sqlite import SqliteStorage

load_dotenv()

def celsius_to_fh(temperatura_celsius: float) -> float:
    """
    Converte uma temperatura em graus Celsius para Fahrenheit

    Args:
        temperatura_celsius (float): Temperatura em graus Celcius

    Returns:
        Float: temperatura convertida em Fahrenheit
    """
    return (temperatura_celsius * 9/5) + 32


db = SqliteStorage(table_name="agent_session", db_file="tmp/agent.db")


agent = Agent(
    name="Agente do Tempo com banco",
    model=Gemini(id="gemini-2.0-flash"),
    tools=[TavilyTools(), celsius_to_fh],
    add_history_to_messages=True,
    num_history_runs=3,
    markdown=True,
    storage=db,
)

app = Playground(agents=[
    agent
]).get_app()

if __name__ == "__main__":
    serve_playground_app("6_storage:app",reload=True)
