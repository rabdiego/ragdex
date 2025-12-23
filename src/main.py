import streamlit as st
import argparse
from agent import PokeAgent
from retriever import PokeRetriever

def main():
    parser = argparse.ArgumentParser(description="Local Pokédex based on RAG")

    parser.add_argument(
        "--model", 
        type=str, 
        default="llama3.2:3b-instruct-fp16",
        help="Chosen LLM model (default: llama3.2:3b-instruct-fp16)"
    )

    args = parser.parse_args()

    agent = PokeAgent(
        PokeRetriever().get_retriever(),
        model=args.model
    )

    st.title("🔴 RAGDex")
    st.caption("Your local Pokédex powered by ChromaDB")
    if "messages" not in st.session_state:
        st.session_state["messages"] = [{"role": "assistant", "content": "Ask anything about Pokémon!"}]

    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    if prompt := st.chat_input():
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.chat_message("user").write(prompt)
        msg = agent.get_response(prompt)
        st.session_state.messages.append({"role": "assistant", "content": msg})
        st.chat_message("assistant").write(msg)

if __name__ == '__main__':
    main()
