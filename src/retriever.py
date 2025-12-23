from config import DATA_DIR, ROOT_DIR
from langchain_community.document_loaders import JSONLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

class PokeRetriever:
    def __init__(
        self, 
        raw_docs: str = str(DATA_DIR / 'raw_data.jsonl'),
        embedding_model: str = 'BAAI/bge-base-en-v1.5',
        device: str = 'cpu',
        persist_directory: str = str(ROOT_DIR / 'pokedex_db'),
        num_retrieved_nodes: int = 5
    ):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=embedding_model,
            model_kwargs={'device': device},
            encode_kwargs={'normalize_embeddings': False}
        )

        self.persist_directory = persist_directory

        self.vectorstore = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings
        )

        if self.vectorstore._collection.count() == 0:
            self._ingest_data(raw_docs)

        self.retriever = self.vectorstore.as_retriever(search_kwargs={"k": num_retrieved_nodes})


    def _ingest_data(self, raw_docs):
        self.loader = JSONLoader(file_path=raw_docs, jq_schema=".", text_content=False, json_lines=True)
        self.docs = self.loader.load()
        self.vectorstore.add_documents(self.docs)


    def get_retriever(self):
        return self.retriever

