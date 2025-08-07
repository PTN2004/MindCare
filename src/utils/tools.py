from langchain.tools.retriever import create_retriever_tool
from langchain_core.tools import tool

from src.retriever.vector_store import VectorDatabase
from src.ingestion.data_loader import DataLoader
from src.config import settings

docs = DataLoader().load_dir(settings.DATA_PATH)

retriever = VectorDatabase(documents=docs).retriever_db()

mental_health_resource_retriever = create_retriever_tool(
    retriever,
    "mental_health_resource_retriever",
    "Searches for relevant mental health information and resources related to mental health topics."
)

ALL_TOOLS = [mental_health_resource_retriever]
print("===== Mental health resource retriever initialized =====.")
print(mental_health_resource_retriever.invoke("Cách đối phó với căng thẳng"))