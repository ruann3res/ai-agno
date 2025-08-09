from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

from dotenv import load_dotenv

load_dotenv()


agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[YFinanceTools()],
    debug_mode=True,
    instructions="Use a tabela para mostrar a informaçao final. Não inclua nenhum outro texto"
)

agent.print_response("Qual a atual cotaçao da APPLE?")