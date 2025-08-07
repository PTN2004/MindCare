import os
import glob

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from typing import List
from src.config import settings
from src.ingestion.embedding import get_embedding_model


class VectorDatabase:
    def __init__(
        self,
        documents: List[Document]=None,
        vector_store=FAISS,
        index_path: str = settings.INDEX_STORE
    ) -> None:
        self.documents = documents
        self.vector_store = vector_store
        self.embedding = HuggingFaceEmbeddings()
        self.index_store = index_path

        if self.db_exist():
            self.db = self.load_db()
        elif documents:
            self.db = self.bulid_vector_db()
            self.save_db()
        else:
            raise ValueError(
                "No existing vectorstore and no documents provided.")

    def db_exist(self):
        return glob.glob(f"{self.index_store}/*.faiss")

    def load_db(self):
        return FAISS.load_local(self.index_store, embeddings=self.embedding, allow_dangerous_deserialization=True)

    def save_db(self):
        os.makedirs(self.index_store, exist_ok=True)
        self.db.save_local(self.index_store)
        print(f"Vectordatabse saved at {self.index_store}")

    def bulid_vector_db(self):
        if self.documents is None or len(self.documents) == 0:
            raise ValueError("Documents is empty or not chunk to embedding")

        return self.vector_store.from_documents(self.documents,
                                                embedding=self.embedding)

    def retriever_db(self,
                     search_type: str = 'similarity',
                     search_kwargs: dict = {'k': 10}):
        return self.db.as_retriever(
            search_type=search_type,
            search_kwargs=search_kwargs
        )
