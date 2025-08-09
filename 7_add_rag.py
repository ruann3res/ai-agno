from agno.agent import Agent
from agno.models.google import Gemini
from agno.playground import Playground, serve_playground_app
from agno.embedder.google import GeminiEmbedder
from dotenv import load_dotenv
from agno.storage.sqlite import SqliteStorage
from agno.knowledge.pdf import PDFKnowledgeBase, PDFReader
from agno.vectordb.chroma import ChromaDb

load_dotenv()

gemini_embedder = GeminiEmbedder()

vector_db = ChromaDb(
    collection="recipes",
    path="tmp/chromadb",
    embedder=gemini_embedder  
)

knowledge = PDFKnowledgeBase(
    path="docs/GlobalEVOutlook2025.pdf",
    vector_db=vector_db,
    reader=PDFReader(chunk=True),
    embedder=gemini_embedder
)

knowledge.load()


db = SqliteStorage(table_name="agent_pdf_session", db_file="tmp/agent_pdf.db")


agent = Agent(
    name="Agente de PDF",
    model=Gemini(id="gemini-2.0-flash"),
    add_history_to_messages=True,
    knowledge=knowledge,
    instructions="Voce deve chamar o usuario de Senhor(a).",
    description="Responda sempre em portugues",
    num_history_runs=3,
    markdown=True,
    storage=db,
)

app = Playground(agents=[
    agent
]).get_app()

if __name__ == "__main__":
    serve_playground_app("7_add_rag:app",reload=True)