from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

class PokeAgent:
    def __init__(
        self,
        retriever,
        model: str = 'llama3.2:3b-instruct-fp16'
    ):
        self.retriever = retriever

        self.llm = OllamaLLM(
            model=model,
            num_gpu=0
        )

        self.template = """
        You are an advanced Pokédex. Use the context below to answer the user's question.
        If you don't know the answer based on the context provided, tell that the data are unknow.
        Answer briefly, with at most one or two lines of text.

        Context: {context}
        Question: {question}
        """
        self.prompt = ChatPromptTemplate.from_template(self.template)

        self.chain = (
            {"context": self.retriever, "question": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | StrOutputParser()
        )
    

    def get_response(self, query: str):
        return self.chain.invoke(query)

