# RAGDex

Local Pokédex based on RAG, using Langchain and ChromaDB.

## Dependencies

You should have:

- uv installed
- ollama installed
- streamlit installed

## How to run?

First, prepare the virtual environment by running `uv sync`

Then, create the `raw_data.jsonl` file by running `uv run python src/scrape_dex.py`.

Then, initiate your Ollama server with `ollama serve`, and make sure to have some LLM already installed (our default is `llama3.2:3b-instruct-fp16`).

Finally, run with `uv run streamlit run src/main.py`