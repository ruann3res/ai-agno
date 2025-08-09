from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.tavily import TavilyTools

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
    model=Gemini(id="gemini-2.0-flash"),
    tools=[TavilyTools(), celsius_to_fh],
    markdown=True,
)

agent.print_response("Use suas ferramentas para pesquisar a temperatura de hoje em uberlandia")