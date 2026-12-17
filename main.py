from dotenv import load_dotenv
load_dotenv()

from langchain_core import __version__ as core_version
# from langgraph import __version__ as graph_version
from langchain_ollama import ChatOllama

def main():
    llm = ChatOllama(model="mimo-24k", base_url="http://localhost:11434")
    response = llm.invoke("say 'setup complete'")
    print(f"LangChain Core Version: {core_version}")
    print(f"Response: {response.content}")

if __name__ == "__main__":
    main()
