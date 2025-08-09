from agno.agent import Agent
from agno.models.groq import Groq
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
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[TavilyTools(), celsius_to_fh,],
    debug_mode=True,
    #instructions="Use a tabela para mostrar a informaçao final. Não inclua nenhum outro texto"
)

agent.print_response("Use suas ferramentas para pesquisar a temperatura de hoje em uberlandia")