from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.tavily import TavilyTools
from agno.playground import Playground, serve_playground_app
from dotenv import load_dotenv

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

agent = Agent(
    name="Agente do Tempo",
    model=Gemini(id="gemini-2.0-flash"),
    tools=[TavilyTools(), celsius_to_fh],
    markdown=True,
)

app = Playground(agents=[
    agent
]).get_app()

if __name__ == "__main__":
    serve_playground_app("5_playground:app",reload=True)

# agent.print_response("Use suas ferramentas para pesquisar a temperatura de hoje em uberlandia")