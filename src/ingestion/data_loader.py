import os
import glob
import tqdm
from typing import List, Union
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from .text_splitter import TextSplitter
from .text_clear import remove_to_utf8


def load_document(doc_path: str) -> List:
    docs = PyPDFLoader(doc_path, extract_images=True).load()
    return docs


class DataLoader:
    def __init__(self,
                 split_kwargs={
                     "chunk_size": 512,
                     "chunk_overlap": 20
                 }
                 ):
        self.splitter = TextSplitter(**split_kwargs)

    def load(self, document_path: Union[str, List[str]]):
        if isinstance(document_path, str):
            document_path = [document_path]

        total_file = len(document_path)
        documents = []
        with tqdm.tqdm(total=total_file, desc="Load file: ") as bar:
            for doc_path in document_path:
                doc = load_document(doc_path)
                documents.extend(doc)
                bar.update(1)

        return self.splitter(documents)

    def load_dir(self, dir_path: str):
        if not os.path.isdir(dir_path):
            raise ValueError("Path must is directory!")

        files = glob.glob(f"{dir_path}/*.pdf")
        assert len(files) > 0, f"No pdf in {dir_path}"
        return self.load(files)
