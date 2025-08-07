from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List


class TextSplitter:
    def __init__(
        self,
        chunk_size: int = 512,
        chunk_overlap: int = 20,
        separators: List[str] = ["\n\n", "\n", " ", ""]
    ) -> None:
        self.splitter = RecursiveCharacterTextSplitter(
            separators=separators,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def __call__(self, documents):
        return self.splitter.split_documents(documents)
    