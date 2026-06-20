from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3",
    temperature=0.2
)

result = llm.invoke("Suggest a project name.")

print(result.content)